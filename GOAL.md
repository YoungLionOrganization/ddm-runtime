# DDM-01-R · Check the runtime boundary for lazy values

**Status** — Supporting

Coordinate through ddm-core DDM-01. Limit work to the inspection and interoperability boundary in 14.2.5–14.2.6. No interpreter, database or opcode expansion.

## Required outcomes

1. Map lazy view ownership, lifetime and resource accounting to the core/runtime separation contract. Identify the exact core and conformance cases used.
2. Exercise harmless metadata inspection with a valid value, an unresolved reference, a stale view and an exhausted budget. Verify expected outcomes and zero invocation, code loading or host-adapter calls using a counting test double.
3. If there is no runtime adapter, provide and run an independent executable boundary fixture for these cases. Label the fixture's coverage precisely. Do not claim production adapter support. Record results and cross-repository case mapping.

## Completion

Deliver the tested boundary fixture or adapter checks on main with revision and zero-call evidence. Keep broader integration milestones open until separately proven.

Only the [ddm-core coordinator](https://github.com/YoungLionOrganization/ddm-core/blob/main/GOAL.md) closes this supporting assignment. Preserve its evidence and reset this file when the shared revision set passes. Return to the coordinator without completing its Codex thread.

Follow [RULES.md](RULES.md) for evidence, interruption and reset. Only the listed outcomes are in scope. [ROADMAP.md](ROADMAP.md) supplies the detailed contracts.
