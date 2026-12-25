# SPDX-License-Identifier: LGPL-3.0-only
"""DDM-01-R inspection model only. No production runtime adapter exists."""
import unittest
from dataclasses import dataclass
from unittest.mock import Mock


@dataclass(frozen=True)
class View:
    owner: object
    opaque: bytes
    target: int | None = None


@dataclass
class Inspection:
    owner: object
    remaining: int
    effects: Mock

    def inspect(self, view):
        if self.remaining == 0:
            return "resource_limit"
        self.remaining -= 1
        if view.owner is not self.owner:
            return "stale"
        if view.target is not None:
            # This inspection context deliberately has no target directory.
            return "unresolved"
        return ("opaque", view.opaque, "runtime_missing")


class Boundary(unittest.TestCase):
    def test_inspection(self):
        owner = object()
        effects = Mock(spec=["invoke", "load_code", "host_adapter"])
        inspection = Inspection(owner, 3, effects)
        valid = View(owner, b"Ali")
        for case, view, expected in [
            ("LA-early", valid, ("opaque", b"Ali", "runtime_missing")),
            ("LA-missing", View(owner, b"\x02", 2), "unresolved"),
            ("LA-context", View(object(), b"Ali"), "stale"),
            ("LA-budget", valid, "resource_limit"),
        ]:
            with self.subTest(case=case):
                self.assertEqual(inspection.inspect(view), expected)
                counts = [effects.invoke.call_count, effects.load_code.call_count,
                          effects.host_adapter.call_count]
                self.assertEqual(counts, [0, 0, 0])
                print(case, expected, "invoke/load/host", counts)
        self.assertEqual(inspection.remaining, 0)
        self.assertEqual(valid.opaque, b"Ali")


if __name__ == "__main__":
    unittest.main()
