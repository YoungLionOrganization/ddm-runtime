# DDM-02-R · Verify inspection against real core observations

**Status** — Supporting · **Coordinator** — [DDM-02 in ddm-core](https://github.com/YoungLionOrganization/ddm-core/blob/main/GOAL.md)

Read [AGENTS.md](AGENTS.md), [RULES.md](RULES.md), [ROADMAP.md](ROADMAP.md) 14.2.5–14.2.6 and the relevant runtime decisions. Keep DDM-01's simulation as a unit test. Add a separate check that consumes results from the actual mapped adapter.

## Required outcomes

1. Build the pinned core without a runtime dependency. Run the DDM-02-C adapter or use its reproducibly generated observations with exact source revisions. Validate the observation format and reject missing, mismatched or stale inputs.
2. Exercise retained opaque metadata after reader destruction, old versus new snapshots, bounded fallback and a rejected read. Compare actual bytes and results to independent expectations. Preserve unsupported metadata and report unavailable execution explicitly. Distinguish an intact older snapshot from an invalid borrowed view.
3. Check zero invocation, code loading and host-adapter calls during inspection. Test the counters with a harmless local test double and show that a deliberately mismatched observation fails. Do not add a runtime dependency to core or implement an interpreter, database or new wire grammar.
4. Map each case to the relevant spec decision, core operation and conformance ID. State exactly which behavior ran in C++ and which was simulated. Keep unrelated runtime approval milestones open.

## Handoff

Deliver the runnable check and reproducible commands on main. Record the compatible revisions and actual counts. Run the existing boundary tests and `python3 tools/sync_roadmap_refs.py --check`. Only the DDM-02 coordinator resets this file after combined verification and successful applicable CI. Do not end the parent thread.
