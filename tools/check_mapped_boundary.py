# SPDX-License-Identifier: LGPL-3.0-only
"""DDM-02-R. Inspect a local DDM-02-C report against caller-pinned revisions."""
import argparse
import copy
import json
import re
from pathlib import Path
from unittest.mock import Mock

from test_lazy_boundary import Inspection, View

SOURCE = "44444d00010101000101010101001a000001020002000000aabb00"
OPAQUE = {"M-retain": "aabb", "M-fallback": "aabb", "M-failure": "aabb",
          "M-old": "aabb", "M-new": "ccbb", "M-explicit": "ccbb"}
OTHER = {"M-empty": "", "M-cross": "1122", "M-large": "33",
         "M-range": "truncated_input", "M-budget": "resource_limit",
         "M-cancel": "cancelled", "M-short": "io_error",
         "M-types": "-1/18446744073709551616/123e-2/80000000",
         "M-create": "destination_exists", "M-abort": "aabb", "M-retry": "ccbb"}


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate observation")
    return dict(pairs)


def validate(report, core, corpus, windows):
    expected = dict(version=1, source=SOURCE, core=core, corpus=corpus)
    if not isinstance(report, dict) or set(report) != set(expected) | {"observations"}:
        raise ValueError("invalid report")
    if type(report["version"]) is not int or any(report[k] != v for k, v in expected.items()):
        raise ValueError("stale revision or mismatched feature envelope")
    rows = OPAQUE | OTHER | {
        "M-conditional": "unsupported_feature" if windows else "conflict",
        "M-race": "unsupported_feature" if windows else "one-winner",
    }
    if report["observations"] != {"mapped": rows, "buffered": rows}:
        raise ValueError("incomplete or mismatched observation set")


def inspect(report):
    effects = Mock(spec=["invoke", "load_code", "host_adapter"])
    for mode, rows in report["observations"].items():
        old, new = object(), object()
        for case in OPAQUE:
            owner = new if case in ("M-new", "M-explicit") else old
            view = View(owner, bytes.fromhex(rows[case]))
            actual = Inspection(owner, 1, effects).inspect(view)
            if actual != ("opaque", bytes.fromhex(OPAQUE[case]), "runtime_missing"):
                raise ValueError(case)
            if case == "M-old" and Inspection(new, 1, effects).inspect(view) != "stale":
                raise ValueError("old handle accepted under a different owner")
        # A rejected core read must not supply a payload to the inspector.
        if rows["M-budget"] != "resource_limit" or rows["M-range"] != "truncated_input":
            raise ValueError("unexpected read success")
        counts = (effects.invoke.call_count, effects.load_code.call_count, effects.host_adapter.call_count)
        if counts != (0, 0, 0):
            raise ValueError("inspection had side effects")
        print(mode, "opaque preserved, runtime_missing, stale and denied reads checked, calls", counts)
    # Exercise each counter only after the inspection interval.
    effects.invoke()
    effects.load_code()
    effects.host_adapter()
    if any(method.call_count != 1 for method in (effects.invoke, effects.load_code, effects.host_adapter)):
        raise ValueError("counter control failed")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    parser.add_argument("core")
    parser.add_argument("corpus")
    parser.add_argument("--windows", action="store_true")
    args = parser.parse_args()
    pins = args.core, args.corpus, args.windows
    if any(not re.fullmatch("[0-9a-f]{40}(?:[0-9a-f]{24})?", pin) for pin in pins[:2]):
        raise ValueError("full revisions required")
    report = json.loads(args.path.read_text(), object_pairs_hook=unique)
    validate(report, *pins)
    inspect(report)
    for fault in ("missing", "bytes", "revision"):
        bad = copy.deepcopy(report)
        if fault == "missing":
            del bad["observations"]["buffered"]["M-range"]
        elif fault == "bytes":
            bad["observations"]["mapped"]["M-old"] = "ccbb"
        else:
            bad["core"] = "stale"
        try:
            validate(bad, *pins)
        except ValueError:
            print("rejected", fault)
        else:
            raise ValueError("control accepted")


if __name__ == "__main__":
    main()
