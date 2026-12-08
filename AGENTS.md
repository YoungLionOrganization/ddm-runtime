# Development rules

Review the Git history, local changes, relevant source section and roadmap acceptance criteria before starting. Verify directly related code, tests and documentation together. Commit each completed, meaningful change with a concise English Conventional Commits message. Exclude temporary output and secrets.

Use a dedicated branch for substantial development. Record relevant test and build results before opening a pull request. Respect branch protections and preserve the detailed commit history. Rewriting history requires an explicit user request or repository policy.

For a change to format behavior, link the decision in ddm-spec and the corresponding case in ddm-conformance. In the pull request, identify affected targets and versions, and provide the evidence for the change. Record unresolved questions in the decision log.

For runtime changes, name the stage that owns the behavior: file inspection, dependency resolution, verification, authorization or execution. Provide the input and observable result that distinguish the change. For example, a denial test should record how many times the host operation was called. A passing result requires zero calls.

## Mandatory targeted architecture context

Read [shared architecture preamble](ARCHITECTURE.md#L1-L50) once, then selected roadmap stable IDs and linked lines, necessary ancestors and [RTD decisions](docs/OPEN-DECISIONS.md). Avoid reading all DESIGN.md or ARCHITECTURE.md by default. Opening/inspection/verification never executes code or contacts host adapters. Resolve only explicit preparation, pin verified immutable code/deps, authorize every invocation, default deny and attenuate nested grants. Charge before work/allocation and share budgets; no native automatic loading or target fallback after effects. No speculative wire/opcode allocation or legacy reinterpretation. Record independent actual evidence, including denial zero-call counters, before checking. Run `python3 tools/sync_roadmap_refs.py` and `python3 tools/sync_roadmap_refs.py --check` after architecture edits and keep changes together in atomic Conventional Commits. No release/tag without owner authorization.
