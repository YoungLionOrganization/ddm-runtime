# Development rules

## Current assignment and handoff

Read [RULES.md](RULES.md) and [GOAL.md](GOAL.md) before selecting work. For a file-driven `/goal`, use the named outcomes to limit roadmap selection. Follow explicit owner requests independently. An idle goal authorizes no backlog work.

Separate inspection from execution. Use isolated fixtures and record zero-call counters for operations that must have no side effects.

On every resume compare remote main, your working revision and existing evidence. Record the next unmet check before yielding. Preserve the goal on failure or interruption. For a supporting goal, return results to its coordinator and keep the parent thread active. For a standalone goal, verify the reset on main before marking the Codex goal complete.


Review the Git history, local changes, relevant source section and roadmap acceptance criteria before starting. Verify directly related code, tests and documentation together. Commit each completed, meaningful change with a concise English Conventional Commits message. Exclude temporary output and secrets.

Use a dedicated branch for substantial development. Record relevant test and build results before opening a pull request. Respect branch protections and preserve the detailed commit history. Rewriting history requires an explicit user request or repository policy.

For a change to format behavior, link the decision in ddm-spec and the corresponding case in ddm-conformance. In the pull request, identify affected targets and versions, and provide the evidence for the change. Record unresolved questions in the decision log.

For runtime changes, name the stage that owns the behavior: file inspection, dependency resolution, verification, authorization or execution. Provide the input and observable result that distinguish the change. For example, a denial test should record how many times the host operation was called. A passing result requires zero calls.

## Mandatory targeted architecture context

Read [shared architecture preamble](ARCHITECTURE.md#L1-L50) once, then selected roadmap stable IDs and linked lines, necessary ancestors and [RTD decisions](docs/OPEN-DECISIONS.md). Avoid reading all DESIGN.md or ARCHITECTURE.md by default. Opening/inspection/verification never executes code or contacts host adapters. Resolve only explicit preparation, pin verified immutable code/deps, authorize every invocation, default deny and attenuate nested grants. Charge before work/allocation and share budgets; no native automatic loading or target fallback after effects. No speculative wire/opcode allocation or legacy reinterpretation. Record independent actual evidence, including denial zero-call counters, before checking. Run `python3 tools/sync_roadmap_refs.py` and `python3 tools/sync_roadmap_refs.py --check` after architecture edits and keep changes together in atomic Conventional Commits. No release/tag without owner authorization.

## Owner workflow · Atomic & Incremental Commits

These defaults apply to every personal and organization project unless the owner explicitly changes them. Keep repository-specific constraints in force. Inspect the tree, working changes, history, relevant policies and nearest instructions before editing. Preserve unrelated work. Break the task into observable increments with a check for each.

- Review the diff, run relevant checks and commit each meaningful increment promptly during development. Never save the entire task for a final batch. Prefer a single file when independent. Keep coupled changes together so each commit remains coherent, reviewable, traceable, reversible, testable and buildable. Never split just to increase the count.
- Separate features (`feat`), fixes (`fix`), architecture and restructuring (`refactor`), formatting and visual changes (`style`), optimization (`perf`), tests (`test`), documentation (`docs`), build and packaging (`build`), automation (`ci`), maintenance (`chore`) and reversions (`revert`) when independent. Isolate dependencies, cleanup, security, platform compatibility and newly discovered defects by purpose. Update tests and documentation alongside behavior.
- Use short, specific English Conventional Commits. Add a scope, explanation of why or breaking change notice where useful. Check staged files for unrelated edits, secrets, temporary files and unnecessary build output.
- Use a suitable branch for substantial changes. Respect permissions and branch protections. Before a PR review changes, build status and relevant test results. Preserve the incremental history in review. Avoid unnecessary squash. Rewrite history only on explicit request or when repository policy requires it.

## Working with the engineering plugins

Apply each practice within its scope. Follow the project's own release, compatibility and review rules even when a tool is unavailable.

- **GitHub** · Confirm owner, repository, branch and revision. Read applicable issues, reviews and checks. Link changes to requirement IDs and evidence. Separate local results from remote CI. Never infer permission to publish, merge or change protection from write access.
- **Superpowers** · Select relevant skills first. Clarify material design choices and acceptance criteria before substantial implementation. Plan small verifiable steps. Reproduce bugs and trace the cause before fixing. For behavior changes, run a failing test, make it pass, then refactor. Check review feedback against the source. Run fresh verification and read its output before claiming completion.
- **Ponytail** · Question speculative scope. Reuse local code, then standard library and native capabilities before adding dependencies or custom machinery. Choose the smallest maintainable change that meets the contract. Preserve error handling, security, accessibility and tests. Measure before optimizing.
- **No AI Slop** · Keep the author's voice, vocabulary, uncertainty and meaning. Make minimal edits. Replace generic claims, filler and canned contrasts with concrete behavior, paths and results. Never invent citations, numbers or endorsements. For detection alone, quote the pattern and suggest a fix without rewriting or guessing authorship.
- **Elephant-Goldfish Model** · As builder, capture goals, assumptions, decisions and evidence. As reviewer, check the artifact against requirements with fresh context, looking for counterexamples, omissions and drift. Resolve findings with evidence and repeat affected checks. Distinguish self-review from independent review. When a phased protocol is invoked, respect its explicit checkpoints and approval boundaries.

## Security and evidence

Use the YoungLion security review approach within authorized scope. Trace data across trust boundaries, check permissions, dependency provenance, logs and CI exposure. Use synthetic fixtures, redact sensitive data and report private findings privately. Separate verified impact from hypotheses. Record the affected path, conditions, minimal fix, regression check and remaining risk. Keep credentials and personal data out of examples.
