# Open runtime decisions

2026-12-08. All entries OPEN. RTD IDs belong to ddm-runtime; shared wire WD IDs belong to ddm-spec. No proposed opcode, logical type, implementation kind or durable grammar is activated by this register.

| ID | Decision | Architecture | Required closure | Status |
| --- | --- | --- | --- | --- |
| RTD-001 | Language, build and module architecture | 1.2, 19.1.1 | C++20/CMake and installed core candidate | OPEN |
| RTD-002 | Runtime version and capability matrix | 1.1, 19.1.2 | Independent IR/ABI/cost schedule/version namespaces | OPEN |
| RTD-003 | FUNCTION/FUNCTION_REF wire activation | 2.1,2.3, 19.1.3 | Spec WD-030; candidate historical IDs not active | OPEN |
| RTD-004 | Function registry identity and scope | 2.1, 19.1.4 | Stable namespace/ID/version; display name not identity | OPEN |
| RTD-005 | Signature and canonical type identity | 2.2, 19.1.5 | Arity, nullable, schema/custom context and equality | OPEN |
| RTD-006 | Pinned versus constrained references | 2.3, 19.1.6 | Explicit version/digest binding and compatibility | OPEN |
| RTD-007 | Implementation descriptor grammar | 3.1, 19.1.7 | Kind/version/content and effects | OPEN |
| RTD-008 | Dependency constraint and catalog policy | 3.2, 19.1.8 | No ambient resolution, explicit graph and matching | OPEN |
| RTD-009 | Deterministic target selection | 3.3, 19.1.9 | Eligibility, priority/ties, pre-effect fallback only | OPEN |
| RTD-010 | Closure capture grammar | 4.1, 19.1.10 | Portable exact values, no native state | OPEN |
| RTD-011 | Reference capture snapshot and lifetime | 4.1,4.2, 19.1.11 | Pinned/current explicit, stale target, DB binding | OPEN |
| RTD-012 | Stack versus register/SSA machine | 5.1, 19.1.12 | Typed stack candidate, verifier and encoding tradeoff | OPEN |
| RTD-013 | IR envelope and opcode allocation | 5.1,6.1, 19.1.13 | Exact versioned grammar after spec review | OPEN |
| RTD-014 | Branch target and unreachable code | 5.1,7.2, 19.1.14 | Instruction ordinal/byte offset, structural validation | OPEN |
| RTD-015 | Constant/local and initialization policy | 5.2, 19.1.15 | Exact types, bounds and definite assignment | OPEN |
| RTD-016 | Instruction semantics and type effects | 6.1,6.2, 19.1.16 | Symbolic operations until approved table | OPEN |
| RTD-017 | Abstract type joins and return validation | 7.2, 19.1.17 | Compatible stack, definite assignment, all reachable returns | OPEN |
| RTD-018 | Verifier work and artifact sealing | 7.1–7.3, 19.1.18 | Independent limits, exact immutable binding | OPEN |
| RTD-019 | Interpreter and call frame model | 8.1,8.2, 19.1.19 | Explicit frames, depth and return convention | OPEN |
| RTD-020 | Integer arithmetic and width growth | 9.1, 19.1.20 | Exact INT/UINT, underflow/division/bitwise | OPEN |
| RTD-021 | Decimal/float/temporal semantics | 9.2, 19.1.21 | Precision, rounding, deterministic profile | OPEN |
| RTD-022 | Nested and special logical type operations | 9.3, 19.1.22 | Core exact types; COLOR/UUID/GRADIENT activation gated | OPEN |
| RTD-023 | Versioned base and dynamic fuel schedule | 10.1, 19.1.23 | Charge before work and bounded bigint/collection | OPEN |
| RTD-024 | Memory accounting and ownership | 10.2, 19.1.24 | Retained/peak/scratch, global and nested caps | OPEN |
| RTD-025 | Depth and nested budget propagation | 8.2,10.1–10.3, 19.1.25 | Root counts, shared remaining budgets | OPEN |
| RTD-026 | Deadline, cancellation and scheduling | 10.3, 19.1.26 | Controlled clock, blocking adapter eligibility | OPEN |
| RTD-027 | Capability identity and scope | 11.1, 19.1.27 | Default deny, host-issued grants, no serialized authority | OPEN |
| RTD-028 | Attenuation, reentry and revocation | 11.1, 19.1.28 | Intersection, no escalation, pre-effect recheck | OPEN |
| RTD-029 | Host adapter and effect semantics | 11.2, 19.1.29 | Typed requests, zero-call denial, partial/unknown effects | OPEN |
| RTD-030 | Isolation and trusted computing base | 11.3, 19.1.30 | Interpreter/worker/WASM/native tier and OS assumptions | OPEN |
| RTD-031 | Deterministic mode and environmental input | 12.1, 19.1.31 | Pinned inputs/order/deps, time and RNG explicit | OPEN |
| RTD-032 | Cache/optimization and metering | 12.2, 19.1.32 | Immutable cache keys, reauthorize, same charges | OPEN |
| RTD-033 | WASM embedding and limits | 13.1, 19.1.33 | Validate and authorize before instantiation, no ambient imports | OPEN |
| RTD-034 | Native ABI and isolation | 13.2, 19.1.34 | No untrusted in-process native baseline | OPEN |
| RTD-035 | Expression/lazy/external/remote scope | 13.3, 19.1.35 | Explicit preparation, network grant and effect outcome | OPEN |
| RTD-036 | DB UDF and transaction integration | 14.1, 19.1.36 | Explicit invocation, snapshot binding and shared budget | OPEN |
| RTD-037 | Core-only preservation and migration | 14.2, 19.1.37 | No execution dependency; versioned compatibility | OPEN |
| RTD-038 | Public API/ABI and ownership | 15.1, 19.1.38 | Opaque handles, no forged verified artifact | OPEN |
| RTD-039 | Diagnostic taxonomy and trap policy | 16.1, 19.1.39 | Stage/error/source offsets, terminal policy failures | OPEN |
| RTD-040 | Independent security/resource test oracle | 17.1,17.2, 19.1.40 | Zero-call counters, exact limits and independent fixtures | OPEN |
| RTD-041 | Benchmark and release gate | 17.3,18.1, 19.1.41 | Observed reproducible evidence and authorization | OPEN |

Closure template: RTD ID / owner / date / status; alternatives and rationale; exact observable semantics or versioned grammar; dependencies on WD decisions; old/new compatibility; resource and effect boundary; independent positive/negative/denial fixtures and expected values; actual reports and pinned revisions; outstanding work. Keep rejected/superseded history. Never infer approval from implementation or execution.
