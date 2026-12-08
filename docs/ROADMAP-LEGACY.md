# Runtime roadmap

The runtime owns function metadata validation, DDM-IR verification and explicitly authorized execution. All milestones are planned. The case names below identify proposed fixtures in this document. They become release evidence once the specification decisions, versioned fixtures, runner and results are linked.

The first three milestones preserve the original delivery order. A core reader can expose a FunctionRef before an interpreter exists. The first executable target proposed here is a small DDM-IR implementation with integer arithmetic and control flow. Further implementation kinds depend on their own verification and authorization contracts.

## 1. Inspect declarations and resolve references

**Inputs.** The core reader supplies parsed Function Registry and Dependency Registry entries, the enclosing document identity and a FunctionRef. The metadata contract depends on the specification's framing, version and feature rules.

**Work.** Preserve identity and version constraints, parameter and return types, implementation descriptors, required capabilities, dependency descriptors and closure captures. Make inspection available without execution. Report structural faults separately from the inability to satisfy a dependency at call time. Resolve executable dependencies only during explicit preparation against a caller-supplied catalog. Surface the identity of each unresolved mandatory dependency.

| Proposed fixture | Observable acceptance condition |
| --- | --- |
| `inspect-reference` | Opening a record and listing its referenced function's signature results in zero invocation, host resolver, module-loader and download calls. |
| `missing-dependency` | An explicit preparation request against an empty catalog reports the requested dependency identity and constraint. The function body is never entered. |
| `incompatible-implementation` | A descriptor that only offers a native implementation for a different ABI or architecture stays inspectable. Its call cannot be prepared on this host. |
| `ambiguous-function-id` | Two entries that violate the chosen registry uniqueness rule produce a structural diagnostic identifying the conflicting key. |

**Exit evidence.** Publish one valid metadata fixture and its decoded summary, at least one negative fixture, reader and schema revisions, a resolver trace and zero-call counters for file inspection. Link decisions on identity scope, version binding and dependency matching.

## 2. Verify DDM-IR before execution

**Inputs.** A resolved DDM-IR body, declared signature, permitted instruction-set version and limits for verification. The specification must define instruction boundaries, operand types, branch targets, arithmetic and call effects for the supported subset.

**Work.** Decode the complete body into instruction boundaries. Check operands, indices and branch targets, then propagate abstract types along possible control-flow paths. Validate call arguments and all reachable return sites. Bound verifier effort independently of the later execution allowance.

| Proposed fixture | Observable acceptance condition |
| --- | --- |
| `verify-add` | A body that loads two UINT parameters, adds and returns verifies against a UINT result. The verifier produces no host side effects. |
| `invalid-instruction` | An unknown required opcode or truncated operand prevents verification. The diagnostic locates the instruction in the body. |
| `invalid-target` | A branch to a non-instruction boundary or outside the body fails before dispatch. |
| `inconsistent-join` | A branch whose two incoming paths provide incompatible operand states fails before execution. |
| `invalid-return` | A reachable return with an incompatible logical type fails even when another branch returns a valid value. |

**Exit evidence.** Publish the supported instruction list, the verifier trace for a small branching function and a result per fixture. Include the expected diagnostic stage and actual location of rejection. Record the outcomes for the instruction immediately before and immediately after a valid branch target boundary.

## 3. Execute an authorized call within limits

**Inputs.** A verified artifact, typed arguments, a host grant, an execution policy and budgets for instructions, memory, recursion and elapsed time. Execution must bind to the verified artifact and its dependency identities.

**Work.** Apply grants to each invocation and propagate limits across nested calls. Implement arbitrary-precision integer operations within the memory budget. Define instruction charging and deadline sampling before publishing exact resource results. Return structured diagnostics for denial, exhaustion and call failures.

| Proposed fixture | Observable acceptance condition |
| --- | --- |
| `wide-add` | An authorized pure call returns `UINT(256)` for `UINT(255) + UINT(1)` on every supported target. |
| `denied-host-call` | A request whose grant excludes a required capability yields a denial and zero calls to the host adapter. |
| `instruction-boundary` | Run an operation with the specified cost at budgets immediately below, at and above that cost. The smallest budget fails before uncharged work executes. |
| `nested-budget` | A nested or recursive call that crosses the shared limit fails with the exhausted resource identified. |
| `large-value` | A big-integer result that exceeds the allowed allocation fails before allocation. The next independent invocation still runs. |
| `deadline` | A runner with a controlled clock observes cancellation at the specified check point and reports a deadline diagnostic. |
| `repeat-pure-call` | With fixed arguments, verified bytes, dependencies and policy, repeated runs agree on the specified logical result or structured error. |

**Exit evidence.** Link the policy and accounting revisions, target/runtime version, semantic results, host-adapter call counts and measured resource counters for each fixture. Distinguish deterministic operation counts from time-based cancellation.

## 4. Qualify additional execution targets

List candidate WASM, native, external and remote implementations independently. Before claiming support for one, document its version and platform constraints, validation boundary, dependency and grant requirements, resource enforcement and failure behavior. An implementation that cannot uphold the requested policy is ineligible for that invocation.

For each approved target, run the same logical function and argument corpus as the DDM-IR reference. Include an incompatible target and an unsatisfied grant in the report. Optional adapters may ship separately. A runtime release claim identifies exactly which implementation kinds and instruction-set versions passed.

## Delivery record

For each milestone, record the specification and decision revisions, runtime and core-reader commits where applicable, conformance case IDs and fixture digests, runner command, target platform, configuration and result link. List known incompatibilities and unresolved decisions. Link predecessor evidence in a pull request when the change relies on an earlier milestone. The repository currently has no implementation or executed results to record.

**Open decisions.** The first release needs decisions on version and closure binding, selection among equivalent implementations, the IR execution model and instruction costs, deterministic host operations, budget propagation, and stable error categories. Track cross-repository decisions in the [specification decision log](https://github.com/YoungLionOrganization/ddm-spec/blob/main/DECISIONS.md). The [technical design](DESIGN.md) gives examples for these decisions.
