# DDM Runtime — Master Architecture and Verified Execution Contract

> Baseline `81cf3e410e6fc3139447df79b02c6470bf441af6c691eb9b097a6e21ac10f3f4` (2026-12-08). Documentation-only repository: no runtime source, build, binary, executed conformance or released execution API. This is a detailed candidate engineering contract, not a ratified IR or wire format.

## Targeted context and authority

Read this shared preamble once, then select stable requirement IDs from [ROADMAP.md](ROADMAP.md) and fetch only linked lines, relevant ancestors, dependencies and applicable decisions. [DESIGN.md](DESIGN.md) preserves original examples, [legacy roadmap](docs/ROADMAP-LEGACY.md) original milestones and fixture names, [RTD register](docs/OPEN-DECISIONS.md) persistent unresolved runtime decisions. [ddm-spec](https://github.com/YoungLionOrganization/ddm-spec/blob/d6da56d4c15e3739cd647eef85d017a6f85b5d0333fe6628e417b7b496ca6a48/ARCHITECTURE.md) owns persistent grammar and WD-030; [ddm-core](https://github.com/YoungLionOrganization/ddm-core/blob/b95daa55d08c99e1d4849cb1b823a19d7fcb9f7e2965c090649ff1f1f4288e28/ARCHITECTURE.md) owns inert parse and exact values; [ddm-conformance](https://github.com/YoungLionOrganization/ddm-conformance/blob/1bb6d6289663c4ead147676347944ace490ae85e0de32af05a6b476f18b1d9f1/ARCHITECTURE.md) owns independent vectors/results; [ddm-db](https://github.com/YoungLionOrganization/ddm-db/blob/831e5607fe5bc0faf3261587274317f4e502b1ea76921cdde8d0a01cc7e44a6f/ARCHITECTURE.md) owns database snapshots, transactions and query semantics. Pins are inspected design baselines, not automatic compatibility approval.

## Architecture and trust boundaries

```text
DDM file -> core parse -> inert registry / FunctionRef / closure inspection
                              | explicit preparation request
                              v
Host-supplied catalog -> bounded resolver -> pinned implementation + dependencies
                              |
                    IR decode -> CFG -> abstract type/effect verifier
                              |
                     immutable VerifiedArtifact
                              |
Explicit host grant + policy + typed arguments -> invocation authorization
                              |
              shared fuel / memory / depth / deadline / cancellation
                              |
                interpreter (baseline) -> exact DDM result or trap
                              |
                   explicit capability gate -> host adapter (optional)
```

No implicit transition from inspection to preparation or invocation. A verifier establishes structural/type properties, not authorization, termination or a proof of sandbox correctness. Grant metadata is never authority. Opening, listing, validating, copying, hashing and reencoding files cannot run functions, resolve external dependencies, load native modules or initiate network requests. Any eligible target must enforce the selected policy before execution; unsupported targets remain inspectable.

## Candidate baseline design (not ratified)

- C++20 and CMake with public core dependency, typed stack IR and predecoded interpreter; alternative register/SSA representations remain open. No numeric opcode allocation or fixed binary IR header approved here.
- First executable target: pure integer arithmetic and control flow, then nested calls and bounded collections. Exactly one INT and one UINT, arbitrary logical width; UINT(255)+UINT(1)=UINT(256), no overflow wrap or new integer type. Native fast path checked before fallback.
- Decode entire bytecode, validate operands and branch boundaries, build CFG, propagate abstract stack types and definite assignment, check every reachable return. Structural decoding includes unreachable bytes. Reject incompatible required features, malformed operands and invalid joins before dispatch.
- Immutable verified artifacts bind exact code/signature/dependency identities, verifier version and policy assumptions. Authorization evaluated separately per invocation. Candidate default exact pinned versions, deterministic selection with explicit ambiguity policy. No fallback after effects may have occurred.
- Base instruction fuel plus dynamic size-dependent work; memory reservation before allocation; shared limits across nested calls; explicit frame stack and checked recursion; monotonic deadline and cancellation checkpoints. Time-based errors separate from deterministic fuel.
- Default deny filesystem, network, shell/process, native library loading, credentials and host memory. Grants supplied by host and attenuated by caller/parent policy; check before adapter entry. Pure call still requires explicit authorization. No automatic WASI imports or untrusted in-process native execution. WASM instantiation may execute start code, therefore authorization and resource limits precede instantiation.
- Raw exact DDM values and logical/canonical equality separate. COLOR candidate 0x0A retains full existing LEN slot format selector; UUID candidate 0x0B true LEN=16; GRADIENT candidate 0x0C true outer LEN. They are not activated in legacy 1.0/1.1. Runtime does not change DDM wire or add private memory metadata. FUNCTION_REF/FUNCTION historical candidate 0x16/0x17 remain pending WD-030. Runtime uses explicit operations; no function auto evaluation during DB open, recovery or schema validation.
- Result and error stage explicit. External effects may be partial/unknown; do not claim rollback or retry automatically. Deterministic mode requires pinned inputs/deps/policy and no ambient environmental access.

## Delivery and evidence gates

R0 foundation; R1 inert metadata; R2 explicit resolver; R3 IR verifier; R4 pure interpreter; R5 capabilities, resource accounting and deterministic mode; R6 independently qualified optional targets and DB integration. Existing 16 named proposed fixtures retained. No implementation, test or release inferred from documentation. Checked means narrow baseline artifact or mapping only. Independent expected bytes, types, logical results, error stage, resource counters and denial zero-call observations required.

## Reference designs, not adopted binary formats

[WebAssembly core specification](https://www.w3.org/TR/wasm-core/) separates decoding/validation and execution, with host embedding and instantiation rules; [Wasmtime security](https://docs.wasmtime.dev/security.html) describes sandbox and embedding security considerations. DDM-IR is independently specified; these references do not imply identical wire, security, performance or required target dependencies. Target version and concrete enforcement must be reviewed separately.

## 1. Governance, component architecture and delivery gates

Module contract and independently verifiable requirements.

### 1.1. Authority, delivery scope and versioning

Spec owns persistent format; core owns inert parse and values; runtime owns explicit preparation and execution; conformance owns independent oracle; DB owns transactions.

#### 1.1.1. Record documentation-only baseline

Five files; no source, build, test or runtime release.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 1.1.2. Preserve historical milestones and requirements

DESIGN.md and old ROADMAP.md retain source and planned fixtures.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 1.1.3. Define runtime capability manifest

Supported IR versions, types, instruction families, targets, policy/limits and unavailable features; report without executing code.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.1.4. Define independent version namespaces

DDM spec, function declaration, implementation, IR instruction set, host ABI, cost schedule and runtime release distinct.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.1.5. Define approval and compatibility protocol

Persistent IDs/grammar require ddm-spec and independent byte fixtures; semantic/policy decisions versioned here; no invented allocations.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.1.6. Define evidence stages

Inspect, resolve, verify, authorize, invoke, publish result; no success in one implies another.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 1.2. Module architecture and build

C++20/CMake candidate using installed public DDM::Core; baseline interpreter only. Optional targets never mandatory dependencies.

#### 1.2.1. Create build and installed package skeleton

Export DDM::Runtime, CTest, optional CLI and adapters, no private core header dependence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.2.2. Define module boundaries

metadata, resolver, IR decoder, verifier, authorization, budget, interpreter, value operations, host adapter, tools; interfaces acyclic.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.2.3. Define public status and diagnostic model

Typed results, safe exceptions at boundaries, stable stage/category, no untrusted data as format strings.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.2.4. Implement version and capability reporting

Compile-time and runtime provider checks, explicit unsupported target, no auto plugin discovery.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.2.5. Define immutable verified artifact ownership

Private construction by verifier, immutable code/dependency bytes and lifetime, no caller-forged validated flag.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.2.6. Establish incremental CI

Debug/release, warnings, sanitizer, cross-platform and installed-package tests; no tag/release without owner approval.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 1.3. Delivery gates

R0 foundation; R1 inert metadata; R2 bounded resolver; R3 verified IR; R4 pure interpreter; R5 capabilities and budgets; R6 additional targets and integration.

#### 1.3.1. Define R0 foundation evidence

Public core package, typed values, error contract, independent harness.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.3.2. Define R1 inspection evidence

Valid and malformed declarations, zero invocation/resolver/loader/download counts.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.3.3. Define R2 preparation evidence

Exact pinned dependency and implementation resolution, missing/ambiguous/ineligible cases.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.3.4. Define R3 verification evidence

Complete decoding, control-flow and abstract typing, bounded work, immutable verified artifact.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.3.5. Define R4 pure execution evidence

Integer and control-flow subset, exact wide-add, deterministic result and structured traps.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.3.6. Define R5 resource and authority evidence

Shared budget, denial before adapter entry, cancellation, nested grants and repeatability.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 1.3.7. Define R6 additional target admission

Per-target validation, isolation, budgets and logical differential results; no broad runtime claim.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 2. Function metadata, signature and reference identity

Module contract and independently verifiable requirements.

### 2.1. Inert function metadata and logical identities

FUNCTION_REF and FUNCTION historical candidate IDs 0x16/0x17 are not activated by this design; spec WD-030 governs. UniversalFunction describes a logical contract; implementation kind is distinct.

#### 2.1.1. Define registry scope and stable function identity

Namespace/registry identity, logical function ID, version and signature identity, display name not identity.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.1.2. Define logical function declaration fields

Name, parameters/returns, signature, implementation list, dependency references, required capabilities and policy metadata.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.1.3. Define metadata extent and feature gate

Approved existing wire framing and optional/required negotiation; no per-value LENLEN or private pointers.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.1.4. Define duplicate and conflicting identity rules

Exact identity/version uniqueness; reject ambiguous declarations, names may coincide.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.1.5. Implement inert metadata inspection

Public core parsed values, list signatures, implementations and dependency requirements without resolving or executing.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.1.6. Define unsupported implementation preservation

Inspect compatible metadata and bounded opaque descriptors where approved; unavailable executable does not invalidate well-formed data.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.1.7. Test zero-effect open/inspect

Count resolver, loader, network, host, runtime dispatch and DB transaction entry; all zero.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 2.1.7.1. Instrument inert file opening

Count invocation, dependency resolution, native loading, host calls and network attempts separately.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 2.1.7.2. Inspect unavailable implementation metadata

Retain valid declaration even when runtime or target is not installed; no resolution attempt.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 2.1.7.3. Exercise nested function references

RECORD/LIST/closure and computed-schema declarations remain inert during traversal, hashing and validation.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 2.1.7.4. Verify all counters remain zero

Independent harness fails if any executable resolver or adapter entered.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


### 2.2. Signatures and type constraints

DDM logical types are preserved; ABI and physical widths are not logical signature identity. Optional parameter semantics require explicit version.

#### 2.2.1. Define parameter and result descriptors

Ordered stable parameter IDs, logical type/schema/custom identity, optional/nullability and result count.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.2.2. Define exact signature identity and version

Canonical representation independent of local numeric registry assignments; spec decision before persistent hash.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.2.3. Define positional and named binding

Duplicate/missing/extra arguments, deterministic default handling; defaults inert unless explicitly evaluated.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.2.4. Define logical type and schema compatibility

No implicit narrowing or missing/null coercion; approved exact conversions only.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.2.5. Define multi-result and variadic extension boundary

Baseline fixed arity single result or explicit void; versioned later.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.2.6. Validate signatures during inspection and preparation

Structural errors separate from unsupported type/call mismatch; no executable dependency access.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.2.7. Test signature compatibility

Same UINT across widths, wrong logical type, stale schema, nullable/missing and incompatible arity.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 2.3. FunctionRef binding

A function reference is portable metadata, not a process pointer or implicit call. Pinned identity is default candidate; floating version constraints explicit.

#### 2.3.1. Define reference identity and scope

Document/registry/function/version, stable identity rather than display name, reference width per approved grammar.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.3.2. Define exact and constrained version bindings

Pinned version/digest remains stable; range resolution only explicit preparation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.3.3. Define inline and nested reference contexts

RECORD/LIST/schema/default metadata, no accidental evaluation when visiting values.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.3.4. Define unknown reference and external context policy

Inert unresolved inspectable metadata where allowed; call preparation fails if mandatory target unavailable.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.3.5. Define equality and canonical identity

Reference identity distinct from implementation content and closure environment; no auto dereference in comparison.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 2.3.6. Test name collisions and version drift

Same name across registries, added version, pinned reference, missing target and wrong scope.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 3. Implementation and dependency resolution

Module contract and independently verifiable requirements.

### 3.1. Implementation descriptors

One logical function can have multiple implementations. Candidate kinds DDM_IR, WASM, NATIVE, EXPRESSION, EXTERNAL, REMOTE; lazy behavior a policy, not automatically an executable target.

#### 3.1.1. Define implementation kind and version namespace

Stable local descriptor IDs independent of logical Type IDs; no platform-specific logical type proliferation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.1.2. Define code content identity

Exact immutable body bytes or authorized reference, digest algorithm and coverage, signature/ABI/IR version binding.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.1.3. Define platform and ABI constraints

OS, architecture, endianness, calling convention, runtime/library versions; unsupported remains inspectable.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.1.4. Define declared effects and capability requirements

Pure/read/write/host effects, deterministic policy, required grants and resource enforcement profile.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.1.5. Define implementation equivalence contract

Same signature/logical semantics, independent target differential oracle; cannot prove equivalence from name.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.1.6. Define descriptor preservation and unknown handling

Bounded optional unknown descriptors retained; required unknown rejects relevant operation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.1.7. Test multiple implementation selection inputs

IR/native/WASM combinations, wrong ABI/digest/signature, unknown required descriptor and missing code.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 3.2. Dependency registry and graph

No implicit package installation, network access, native loading or credential retrieval. Resolver uses explicit host catalog and immutable content identities.

#### 3.2.1. Define dependency descriptor

Namespace/name/version constraint/runtime/ABI/platform/architecture/resource reference and optional required digest.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.2.2. Define version constraint grammar

Exact, approved range semantics and prerelease policy; no implicit newest.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.2.3. Define host-provided dependency catalog

Immutable snapshot, allowlisted artifacts and provenance, no ambient search paths.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.2.4. Implement deterministic dependency matching

Check identity, version, platform, digest and policy; explicit no match or ambiguity.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 3.2.4.1. Match stable dependency identity first

Display-name collision never substitutes a different namespace or resource.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 3.2.4.2. Filter version and target constraints

Use explicit version rule, ABI and architecture; report each ineligible candidate safely.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 3.2.4.3. Verify concrete digest against immutable bytes

Do not trust catalog labels; absent required digest or mismatch rejects.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 3.2.4.4. Resolve ambiguous candidates explicitly

Use approved deterministic tie rule or report ambiguity; no implicit newest or downloads.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 3.2.5. Define transitive dependency graph and cycle policy

Bounded graph; distinguish legal function recursion from unsupported initialization cycles.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.2.6. Define dependency alias and scope rules

Same display name not interchangeable; stable binding and collision rejection.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.2.7. Test graph resolution

Missing transitive dependency, cycle, conflicting constraints, same-name registry, digest mismatch and resource limit.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 3.3. Preparation and implementation selection

Prepare is explicit. Candidate selection is deterministic among eligible implementations; authorization and effect enforcement separate. Never fall back after effects may have started.

#### 3.3.1. Define preparation request and result

FunctionRef, argument/signature expectations, catalog snapshot, permitted targets, policy and verification budget.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.3.2. Filter implementation compatibility

Version, ABI, target support, digest, required effects and policy enforceability before loading.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.3.3. Define selection ordering and tie policy

Explicit caller preference and stable rule; ambiguous eligible result rejects unless reviewed tie rule.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.3.4. Bind selected immutable content and dependencies

Freeze concrete versions/digests, signature, closure identity and policy fingerprint.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 3.3.4.1. Pin exact implementation bytes

Verify content digest and retain immutable copy/backing; no mutable path lookup at execution.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 3.3.4.2. Pin concrete transitive dependencies

Freeze identities, versions, type context and hashes; bounded graph and cycles.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 3.3.4.3. Bind signature and captured environment

Exact typed args and capture identity, snapshot policy and compatible IR version.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 3.3.4.4. Record policy assumptions

Bind verifier revision and enforcement profile, but never turn prepared artifact into a reusable grant.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 3.3.5. Define pre-execution fallback policy

Only when no effect has occurred and caller permits; no fallback after invocation starts.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.3.6. Implement bounded preparation trace

Report candidates and rejection reasons without exposing secrets or executing module initialization.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 3.3.7. Test deterministic selection

Candidate order changes, unavailable target, unsatisfied grant, incompatible policy and digest substitution.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 4. Closures and portable references

Module contract and independently verifiable requirements.

### 4.1. Closures and captured values

Portable environment consists only of DDM values or approved portable references. No native memory, ambient credentials, host handles or process state serialized.

#### 4.1.1. Define capture modes and descriptor identity

Ordered named/ID captures, by-value and reference modes separate, type and scope bound.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 4.1.2. Define by-value capture ownership

Exact typed bytes/context, immutable snapshot or explicit copy; preserve NULL/MISSING and original bits.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 4.1.3. Define by-reference capture resolution

Stable document/record identity, snapshot and generation; resolve only explicit preparation/invocation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 4.1.3.1. Resolve captured logical reference only on explicit call

Validate stable identity, generation, permitted resource scope and requested binding.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 4.1.3.2. Pin required snapshot

Retain old snapshot when available and authorized; otherwise fail rather than silently read current value.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 4.1.3.3. Validate captured target type and lifetime

Stable reference resolution, exact descriptor and retained backing, no dangling host pointer.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 4.1.3.4. Test relocated or deleted DB record

Old pinned snapshot sees intended value; unavailable binding rejects; no automatic DB mutation.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 4.1.4. Define saved versus current snapshot policy

Pinned saved snapshot candidate; explicit alternative current binding, unavailable old snapshot fails.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 4.1.5. Define closure signature binding

Captured parameter positions/types, remaining parameters, immutable function version and dependency identities.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 4.1.6. Define closure equality and canonicalization

Exact capture identity and order, no implicit dereference or execution; reference canonical decision gated.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 4.1.7. Test capture lifecycle

Value copy, target moved/deleted, old DB snapshot, unsupported native pointer, cycles and lifetime.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 4.2. Reference access and document lifetimes

References are resolved through explicitly supplied bounded context; no ambient file/network lookup.

#### 4.2.1. Define portable reference resolver interface

Document/snapshot/target identity, permitted scope and operation, structured result.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 4.2.2. Define retained backing and generation checks

Core value views keep valid backing, stale handle rejects, no unaligned native access.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 4.2.3. Define cycle and graph traversal policy

Cycles valid as references, materialization bounded by visited identities/depth/work; no recursive explosion.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 4.2.4. Define mutation policy for captured references

Baseline read-only; write requires explicit capability and transaction boundary.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 4.2.5. Define reference errors separately

Unavailable, stale, wrong scope, wrong type, denied and resource exhausted.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 4.2.6. Test reference resolution

Shared/cyclic graph, revoked snapshot, stale generation, denied scope and zero external IO on open.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 5. DDM-IR model, grammar and metadata

Module contract and independently verifiable requirements.

### 5.1. DDM-IR execution model

Candidate typed stack machine; register/SSA alternatives remain open. Interpreter first, no JIT baseline. DDM-IR is not native ABI or WASM wire format.

#### 5.1.1. Compare stack/register/SSA models

Evaluate verifier complexity, byte size, dispatch, memory and compiler lowering; choose by decision before freeze.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 5.1.2. Define module/function body envelope

IR version, required features, signature reference, constants, locals, code, optional debug metadata and exact extents.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 5.1.3. Define type descriptors and local scope

Approved logical types and context; no new integer width Type IDs.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 5.1.4. Define instruction namespace and operand encodings

Opcode/operand widths and ordering, unknown required rejects, no numeric opcode assignments by this document.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 5.1.4.1. Define opcode table fields

Instruction ID, operand descriptors, version/feature, abstract effects and cost class.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 5.1.4.2. Define complete operand boundaries

Fixed/variable lengths per approved grammar; checked size and canonical policy, no guessed opcode skip.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 5.1.4.3. Define required-feature and unknown-opcode rejection

Unknown executable semantics prevent verification; optional debug data only safely bounded.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 5.1.4.4. Publish independently derived byte worksheet

No numeric opcode allocation in this architecture; fixtures after reviewed spec.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 5.1.5. Define branch target representation

Candidate instruction ordinal or checked byte offset; exact valid boundary rule, no jump into operand.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 5.1.6. Define function body termination and trailing bytes

Complete decode, explicit terminal return/trap, no implicit fallthrough beyond code.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 5.1.7. Publish independent grammar worksheets

Exact byte/offset/type examples after approved version; positive and malformed controls.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 5.2. Constant pool, locals and structured metadata

Constants use approved DDM value framing and immutable backing. No host pointer or capability token serialized as ordinary authority.

#### 5.2.1. Define constant pool count and extent

Checked indices and sizes, immutable typed values, independent metadata width and nesting budget.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 5.2.2. Define local declaration and initialization policy

Logical type, initialized parameters/locals, definite assignment, no uninitialized native memory.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 5.2.3. Define debug/source mapping

Optional bounded metadata, code offsets distinct from document offsets, never trusted for execution semantics.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 5.2.4. Define code section and auxiliary table bounds

No overlapping regions, exact ends, counts and required feature admission.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 5.2.5. Define unknown optional metadata policy

Preserve or ignore only if bounded and nonsemantic; unknown instructions never skip by default.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 5.2.6. Test constants and locals

Empty pool, wrong type/index, truncated value, excessive nesting and uninitialized read.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 6. Instruction families and semantic contracts

Module contract and independently verifiable requirements.

### 6.1. Baseline instruction families

Symbolic mnemonics only, not opcode allocations. Candidate first executable subset: CONST, LOAD_ARG/LOCAL, STORE_LOCAL, ADD/SUB/MUL, comparison, branches, RETURN and TRAP; later families gated.

#### 6.1.1. Define constant and argument load effects

Push exact declared type, bounds and immutable ownership; no conversion.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.1.2. Define local load/store effects

Definite assignment, exact local type, stack pop/push and checked index.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.1.3. Define arithmetic opcode contracts

INT/UINT same logical type and width growth, explicit signed/unsigned underflow and DIV/MOD rules before admission.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.1.4. Define comparison and boolean effects

Exact typed predicate, BOOL branch condition; NULL/MISSING behavior explicitly reviewed.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.1.5. Define branch and jump effects

Valid target, condition consumption and fallthrough rules, backward edges require budget.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.1.6. Define return and trap effects

Declared result count/type, stack discipline and terminal behavior, structured diagnostic.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.1.7. Define stack manipulation effects

DROP/DUP/SWAP candidates, checked stack depth, immutable value ownership.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.1.8. Publish machine-readable opcode table

Version, operand encoding, abstract stack effect, dynamic charge, capability/effect and invalid cases; all candidate until approved.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 6.2. Extended instructions and semantics

Each family independently versioned and admitted only after verifier, interpreter, budget and oracle exist.

#### 6.2.1. Define bitwise and shift semantics

Arbitrary-width signed/unsigned interpretation, negative shift rejects, result size and charge prechecked.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.2.2. Define numeric conversion instructions

Explicit exact/lossy policy, checked range, never silently narrow or change logical type.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.2.3. Define collection and record operations

Exact nested values, bounds, field IDs, NULL/MISSING and copy-on-write; resource charged.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.2.4. Define reference instructions

Explicit resolver/context, read-only baseline, capability and lifetime checks.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.2.5. Define call and indirect call instructions

Declared target signature, verified dependency identity and inherited budget/grants; no arbitrary code address.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.2.6. Define structured error handling extension

Catchable language errors separate from noncatchable denial/resource/cancel/integrity traps.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.2.7. Define optional host operation instruction

Typed capability ID, request schema and declared effects; authorization before adapter entry.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 6.2.8. Test instruction-family admission

Unknown opcode/version, unsupported type, capability absent, wrong stack effect and budget boundaries.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 7. Structural and semantic verification

Module contract and independently verifiable requirements.

### 7.1. Decoder and structural verifier

Decode full instruction stream before executing any part. Verification has separate bounded limits from invocation.

#### 7.1.1. Implement checked body envelope reader

Version/features, exact declared lengths, resource policy and public core reader integration.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 7.1.2. Implement instruction decoder

Table-driven operand width and range, no out-of-bound load, reject truncation and unknown required opcode.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 7.1.2.1. Decode opcode with checked cursor

Read only admitted bytes, reject unknown required opcode and preserve precise body offset.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.1.2.2. Decode each operand using its approved descriptor

Checked count/width, no host narrowing or arithmetic overflow.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.1.2.3. Validate end of instruction

Record immutable decoded representation and exact next offset; no partial decoded operation published.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.1.2.4. Test truncation at every operand boundary

Positive control and each missing byte; no verifier or dispatch over invalid input.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 7.1.3. Build instruction boundary table

Offset to ordinal map, checked count and exact final byte; branches only to approved instruction starts.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 7.1.3.1. Collect instruction starts in bounded storage

Reserve count and index memory before insertion; monotonic checked offsets.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.1.3.2. Resolve target against exact boundary map

Reject inside opcode/operand, negative/outside target and implicit end jump.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.1.3.3. Validate complete body consumption

No trailing undecoded bytes; explicit optional metadata separate.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.1.3.4. Test targets immediately before and after valid boundary

Accept only actual instruction starts; error includes source and target when allowed.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 7.1.4. Validate every encoded operand

Constants/locals/args/function IDs and feature admission, including unreachable bytes.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 7.1.5. Validate branch target and fallthrough

Reject outside body, inside operand and implicit falloff; explicit terminal instruction.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 7.1.6. Validate body/metadata digest

Bind immutable exact bytes and signature; never verify mutable shared buffer then execute changed content.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 7.1.6.1. Retain code content immutably during verification

Copy or pin immutable validated backing; caller cannot mutate after digest check.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.1.6.2. Bind exact type and signature contexts

Include schema/custom registry identity and version in verified artifact.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.1.6.3. Bind dependency digests and verifier version

No substitute same-name implementation or stale verifier cache.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.1.6.4. Verify execution uses sealed artifact

Public API cannot forge verified status; changed bytes require fresh preparation and verification.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 7.1.7. Test structural verifier fixtures

Truncated immediate, invalid target boundary ±1, unknown required instruction, trailing bytes and invalid local index.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 7.2. CFG and abstract type verification

Candidate worklist dataflow over typed stack and definite local assignment. Reachable joins require compatible height/types; no runtime value execution in verifier.

#### 7.2.1. Build basic blocks and control-flow graph

Leaders, successors, predecessors, entry and terminal paths, checked edges/count.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 7.2.1.1. Identify leaders and terminal instructions

Entry, valid branch targets and following instruction where allowed; no implicit falloff.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.1.2. Construct checked successor/predecessor sets

Deduplicate edges without changing semantics, bound count and block indices.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.1.3. Mark reachability from entry

Iterative worklist, bounded visited state; structural validation still covers unreachable bytes.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.1.4. Test CFG independently

Straight line, diamond, loop, unreachable block, invalid fallthrough and branch boundary.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 7.2.2. Define abstract operand state

Stack height and logical types, initialized local bits, declared call/result types and relevant effect facts.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 7.2.3. Implement transfer functions

Pop required abstract types, push declared results, reject underflow and invalid conversions.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 7.2.3.1. Require valid abstract stack inputs

Check height and exact types before pop, no implicit coercion.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.3.2. Apply typed local effects

STORE validates local type and sets initialized state; LOAD requires definite assignment.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.3.3. Apply opcode abstract output

Push declared result types, enforce maximum stack and terminal paths.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.3.4. Compare transfer state to independent worksheet

Each opcode family, wrong type, underflow and malformed local.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 7.2.4. Implement join and definite assignment

Exact compatible stack shape/type, intersection of initialized locals; no implicit coercion.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 7.2.4.1. Compare incoming stack heights

Any incompatible predecessor height fails at join before dispatch.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.4.2. Compare incoming logical types

Exact type and relevant schema context or approved lattice; no inferred lossy widening.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.4.3. Intersect definite-initialization facts

Local initialized only if initialized on every reachable predecessor; requeue on state change.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

###### 7.2.4.3.1. Verify definite assignment at two-path join

One predecessor initializes local, other does not; joined local is uninitialized.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

###### 7.2.4.3.2. Verify loop-carried initialization

Back edge must not make entry path appear initialized; converge conservatively.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

###### 7.2.4.3.3. Verify requeue on changed local state

Previously analyzed successor revisited if intersection removes initialized bit.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


##### 7.2.4.4. Test diamond and loop join states

Incompatible stack/type and uninitialized local path rejects; valid convergence accepted.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 7.2.5. Implement bounded worklist convergence

Monotone finite lattice or reviewed limits, count state/edge transfers and memory independently.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 7.2.5.1. Define finite abstract state lattice

Bound stack/locals/type contexts and monotonic joins; reject unsupported refinement.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.5.2. Charge each verifier transfer and edge

Independent verification work budget, checked counters before processing.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.5.3. Bound worklist memory and revisit count

Deduplicate pending work, reserve state memory, explicit exhaustion diagnostic.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.5.4. Test adversarial CFG and convergence

Large branching/loop graph, tight limits, no invocation on verifier failure.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 7.2.6. Verify every reachable return path

Correct result count/type and stack discipline; reachable falloff rejects, divergent loop policy explicit.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 7.2.6.1. Validate every reachable return type/count

Check declared signature, extra stack rule and exact context.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.6.2. Reject reachable fallthrough

Body end is not implicit return unless future approved grammar explicitly permits it.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.6.3. Define divergent control flow admission

Verification does not prove termination; loops allowed only bounded at runtime.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.2.6.4. Test alternate invalid return

One valid branch cannot hide incompatible result on another branch.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 7.2.7. Define unreachable code policy

Structural validation always, semantic type checking policy explicit; no hidden unsupported instruction.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 7.2.8. Test branch and loop verifier

Inconsistent join, uninitialized local, invalid alternate return, recursion signature and verifier resource exhaustion.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 7.3. Effect verification and artifact sealing

Verification proves admitted structural/type contracts, not termination, semantic equivalence, or absence of every implementation flaw.

#### 7.3.1. Infer or validate declared effect summary

Direct opcode effects and transitive call requirements, conservative unknown rejects relevant policy.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 7.3.2. Verify call targets and signatures

Concrete dependency and closure binding, recursive call graph bounded, no signature substitution.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 7.3.3. Verify capability declarations

Required effects must be declared; verifier never grants actual authority.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 7.3.4. Seal immutable verified artifact

Include IR version, bytes/digest, type context, bound dependencies, verifier revision and approved features.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 7.3.4.1. Make artifact construction private

Only verifier may create sealed representation, public caller cannot toggle trusted flag.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.3.4.2. Store immutable verification identity

Exact code and bound deps/type contexts, IR and verifier revisions, feature/policy assumptions.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.3.4.3. Preserve backing lifetime

Retain immutable buffers while artifact exists; no borrowed mutable code pointer.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 7.3.4.4. Test forged or stale artifact rejection

Invalid handles, changed policy assumptions and content mismatch prevent dispatch.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 7.3.5. Define verification cache key

Exact content identity, signature/type context, dependency identities, verifier policy and revision; grants not inherited.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 7.3.6. Invalidate artifacts on dependency/policy change

Reverify when assumptions change; reauthorize each invocation even cached artifact.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 7.3.7. Test tampering and TOCTOU

Modify code or dependency after verification, wrong cache key, revoked grant, no dispatch.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 8. Interpreter, invocation and call frames

Module contract and independently verifiable requirements.

### 8.1. Invocation lifecycle and interpreter

Explicit call accepts immutable verified artifact, typed args and policy. No automatic initialization or external effects during opening.

#### 8.1.1. Define call state machine

Prepared/verified/authorized/running/completed/trapped/cancelled, no reuse of consumed context without fresh budget.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 8.1.2. Validate typed arguments and captures

Exact signature, schema/context, ownership and bounds before entry.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 8.1.3. Create isolated invocation context

Frame stack, value arena, shared budgets, effective grants and cancellation token; no ambient globals.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 8.1.3.1. Create fresh invocation budget and frame arena

Per-call state isolated, shared global reservations checked.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 8.1.3.2. Bind authorized effective grants

Host-issued invocation scope and cancellation token, no ambient authority.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 8.1.3.3. Bind immutable verified artifact and args

Validate handles/type/lifetime; no re-resolution against mutable catalog.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 8.1.3.4. Ensure cleanup on failed setup

Release partial reservations, no body or adapter entered.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 8.1.4. Implement dispatch loop

Checked instruction ordinal, charge before work, execute verified semantics and explicit PC update.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 8.1.4.1. Fetch verified instruction by checked ordinal

PC within sealed table, no reinterpretation of arbitrary memory.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 8.1.4.2. Compute and reserve semantic work

Charge base and dynamic size-dependent work before effect or allocation.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 8.1.4.3. Execute one admitted instruction

Typed operands, explicit next PC, structured trap and cancellation checkpoints.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 8.1.4.4. Test dispatcher and budget order

Unknown/unverified instruction never runs; insufficient fuel fails before work; no fallthrough.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 8.1.5. Implement operand stack and locals

Bound capacity, type-safe handles, immutable values and deterministic cleanup.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 8.1.6. Implement branches and return

Verified targets, BOOL condition, exact typed result; no fallthrough after terminal.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 8.1.7. Implement trap and unwind

Structured error, release frames/buffers and retain safe effect status; no exception escapes ABI.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 8.1.8. Test pure interpreter baseline

LOAD_ARG, ADD, branches, RETURN, invalid args, loops, trap and fresh independent next call.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 8.2. Call frames, recursion and nested execution

Every nested call shares parent budget and receives attenuated capabilities. Root frame counts under proposed depth rule; exact convention must freeze.

#### 8.2.1. Define frame layout and return continuation

Function identity, PC, locals, operand base, bound captures and remaining shared budget.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 8.2.2. Implement direct calls

Verified target, typed args, charge frame and depth before entry, exact return placement.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 8.2.2.1. Validate callee target and arguments

Exact sealed dependency/signature, effective policy and type context.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 8.2.2.2. Check depth before entering frame

Root convention and remaining shared budget, reserve frame bytes.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 8.2.2.3. Attenuate grants and share resource ledger

No independent allowance reset or inherited ambient authority.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 8.2.2.4. Restore continuation and typed result

Pop frame safely, return exact declared values or unwind terminal trap.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 8.2.3. Implement recursion guard

Check root/nested depth convention, prevent unbounded native recursion via explicit frame stack.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 8.2.4. Implement indirect call admission

Only verified references with matching signature and policy; no raw pointer dispatch.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 8.2.5. Implement tail-call optimization candidate

Preserve semantic depth/charge policy; no bypass of recursion or instruction budget.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 8.2.6. Implement nested error propagation

Noncatchable policy errors unwind, typed language errors only approved handlers.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 8.2.7. Test nested calls and cycles

Depth N−1/N/N+1, recursive loop, shared fuel, denied callee and cleanup.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 9. Exact value and arithmetic engine

Module contract and independently verifiable requirements.

### 9.1. Arbitrary-width integer engine

Exactly one logical INT and one UINT. UINT(255)+UINT(1)=UINT(256). Physical width grows only under resource limits; raw original arguments remain unchanged.

#### 9.1.1. Implement exact native fast path

Checked machine-width add/sub/mul and compare, promote before overflow, never UB.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 9.1.1.1. Check native operands fit

Preserve source width and type; use only proven representable values.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 9.1.1.2. Check result before native operation

Avoid signed overflow, unsigned wrap and invalid shifts; fallback before loss.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 9.1.1.3. Promote to arbitrary precision when necessary

Same logical INT/UINT, no hidden float conversion.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 9.1.1.4. Verify native versus big fallback

Boundary ±1, 255→256, machine max and negative signed limits.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 9.1.2. Implement arbitrary-precision fallback

Public core arithmetic or reviewed bigint library, explicit ownership and bounded allocation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 9.1.2.1. Estimate result and scratch size

Checked limb arithmetic, multiplication upper bound, division/shift work estimates.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 9.1.2.2. Reserve budget before bigint allocation

Include source/result/scratch and capacity growth; fail before disallowed allocation.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 9.1.2.3. Compute exact logical result

Reviewed bigint implementation and sign/zero rules, cancellation where work may be long.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 9.1.2.4. Preserve raw input identity and output type

No in-place mutation of captured or aliased values; exact result comparison.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 9.1.3. Define signed and unsigned subtraction policy

UINT negative result rejects or explicit reviewed promotion; never wrap silently.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.1.4. Define division and remainder

Zero divisor trap; signed quotient/remainder convention, exact integer result and checked work.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.1.5. Define arbitrary-width bitwise and shift

Sign extension policy and checked shift/count/result width, no machine-width mask.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.1.6. Define numeric result width selection

Minimal or declared approved physical width, no new logical Type IDs, explicit schema constraint separately.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.1.7. Test independent integer oracle

1/3/8/9/32+ byte, negative boundaries, huge multiply/divide, zero, exact comparison and native/big equivalence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 9.2. Decimal, floating and temporal extensions

Not first pure integer gate. Semantics and determinism reviewed before admitting opcodes; source raw bits preserved independently of derived results.

#### 9.2.1. Define exact DECIMAL arithmetic

Coefficient/exponent, scale and normalization, checked alignment and no enormous unchecked powers.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.2.2. Define rounding context

Precision/rounding and nonterminating division policy explicit; exact-only rejects nonrepresentable result.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.2.3. Define FLOAT supported precision

IEEE formats, NaN/signed zero/subnormal/infinity, rounding and platform determinism rules.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.2.4. Define float deterministic policy

Reference software path or restricted admitted operations; no fast-math drift under strict mode.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.2.5. Define temporal operations

Approved epoch/unit, checked timestamp/duration, explicit time zone/calendar adapter if needed.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.2.6. Define numeric comparison and promotion

Typed equality vs numeric equivalence, no implicit lossy conversion.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.2.7. Test independent numerical vectors

Decimal scale, division, NaN bits, signed zero, timestamp overflow and cross-platform allowed results.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 9.3. Strings, nested values and proposed special types

Core owns logical representation; runtime operations are explicit and gated by approved type/capability. No alternate runtime wire type IDs.

#### 9.3.1. Implement STRING/BYTES access

UTF8 byte/codepoint distinction, exact slices, embedded NUL and checked indices.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.3.2. Implement LIST/MAP/SET/RECORD operations

Typed identity, bounded growth and traversal, stable fields and missing/null distinction.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.3.3. Define immutable values and copy-on-write

Preserve source raw bits/context, aliases cannot mutate another invocation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.3.4. Gate COLOR/UUID/GRADIENT on approved spec

Candidate 0x0A/0x0B/0x0C; no legacy activation or new runtime types.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.3.5. Define COLOR explicit operations

Exact raw format/channel access, conversion only with rounding/gamut/alpha policy, no implicit normalization.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.3.6. Define UUID explicit operations

Exact 16 RFC octets, typed equality/order and optional generation with explicit entropy grant.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.3.7. Define GRADIENT explicit sampling

Geometry/context/ordered stops preserved; output conversion explicit, no evaluation on load.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 9.3.8. Test exact nested and special-type results

Mixed formats, raw bits, nil vs null, hard stops, schema context, bounded work and unsupported capability.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 10. Fuel, memory, deadlines and cancellation

Module contract and independently verifiable requirements.

### 10.1. Instruction and work accounting

Candidate two-tier fuel: base dispatch plus dynamic operand-size work. Cost schedule versioned; no exact cost claim until reviewed. Charge before unbounded or expensive work.

#### 10.1.1. Define versioned instruction cost schedule

Base cost per opcode, dynamic formulas by operand/result size, fixed deterministic units.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 10.1.1.1. Version base cost schedule

Every supported instruction has positive or explicitly justified cost; no zero-cost execution cycle.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.1.1.2. Define operand-size work charge

Bigint limbs, collection size, compare/copy/hash and host marshalling; formula checked against allowed implementation work.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.1.1.3. Define cost admission and failure semantics

Rejected work charging/refunds explicit, no bypass via caught errors.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.1.1.4. Publish independent cost fixtures

Straight-line total C and dynamic operand cases, exact schedule revision.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 10.1.2. Implement checked charge arithmetic

Saturating/rejecting overflow, budget decrement only after admission, never wrap fuel.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 10.1.2.1. Check cost arithmetic without wrap

Checked addition/multiplication or saturate to reject; no negative budget.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.1.2.2. Reserve sufficient remaining fuel before work

Atomic debit in shared ledger; no execution if cost exceeds remaining.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.1.2.3. Ensure failed charge leaves defined state

No side effects, stable exhaustion status, no hidden reset.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.1.2.4. Test C−1/C/C+1

Verify counters, expected result, zero work entry on insufficient budget.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 10.1.3. Charge loop and branch dispatch

Every iteration charged, no zero-cost backward cycle, optimization cannot remove required semantic charges.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 10.1.4. Charge bigint and collection work

Size-dependent bound for multiply/divide/compare/copy/hash/traversal, preflight allocation and work.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 10.1.4.1. Charge bigint by operand size

Bound compare/add/mul/div/shift independently; no flat instruction count for unbounded arithmetic.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.1.4.2. Charge collection and string traversal

Count elements/bytes, copy and hashing work before allocation or processing.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.1.4.3. Meter long operations in bounded chunks

Check deadline/cancellation and shared budget; algorithm must honor declared cost model.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.1.4.4. Verify large operand exhaustion

Small instruction count but large dynamic charge, reject before expensive work.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 10.1.5. Define rejected work and refund policy

Explicit charge for validation/failed operation, no exploit via repeated failure.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 10.1.6. Implement shared nested fuel

Callee consumes same remaining allowance, no reset or independent unbounded child budget.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 10.1.6.1. Pass one shared fuel ledger to nested calls

Child cannot reset or clone remaining allowance.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

###### 10.1.6.1.1. Debit caller and callee from one ledger

Total consumed cost equals caller plus all nested work; no duplication of allowance.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

###### 10.1.6.1.2. Reject exhausted ledger before callee effect

Body and host entry counters unchanged when shared allowance insufficient.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

###### 10.1.6.1.3. Verify fresh independent call

New authorized invocation receives newly configured budget; no stale state or leakage.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


##### 10.1.6.2. Charge call and frame overhead

Before callee entry; depth and memory checked separately.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.1.6.3. Propagate terminal exhaustion through caller

No handler can regain spent fuel or start unbudgeted child.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.1.6.4. Test nested and recursive limit crossing

Caller consumes most budget; child fails at exact boundary; next independent call fresh.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 10.1.7. Test below/at/above boundaries

C−1 fails before uncharged work, C/C+1 expected results; nested, loop and large operand.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 10.2. Memory budget and value ownership

Account actual retained and peak memory: frames, stack, locals, values, bigint limbs, verifier/cache, temporary buffers, host marshalling. Shared values counted by owned backing, not free unlimited aliases.

#### 10.2.1. Define allocation categories and ownership

Per-invocation arena, shared immutable artifact, pinned backing, scratch and host copy, explicit global/session cap.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 10.2.2. Reserve memory before allocation

Checked requested size, arithmetic and quota, release reservation on failure, no overcommit.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 10.2.2.1. Compute allocation extent before reserve

Checked count*stride/capacity, metadata and scratch included.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.2.2.2. Acquire invocation and global quota

Atomic reservation against both, no bypass via shared backing or adapter.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.2.2.3. Allocate only after reservation

On failure release reservation and report structured resource error.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.2.2.4. Verify peak reallocation and nested pressure

Count old+new buffers simultaneously, no unaccounted temporary capacity.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 10.2.3. Implement bounded value arena

Small inline or packed core storage, immutable shared backing, no per-cell heap requirement.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 10.2.4. Implement temporary and peak accounting

Simultaneous source/result/scratch, bigint capacity and realloc peaks, avoid double representation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 10.2.5. Implement lifetime and reclamation

RAII, reference count or reviewed arena policy, cycles handled without leak, cleanup on all traps.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 10.2.6. Define output budget and retained result ownership

Separate result transfer, caller owns retained value after invocation; global cap remains.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 10.2.7. Test large value and exhaustion recovery

Reject before disallowed allocation, nested frames and large output, fresh call succeeds without leaks.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 10.3. Deadlines, cancellation and concurrency

Monotonic deadline is environmental, not deterministic instruction count. Cooperative cancellation checks documented; cannot guarantee preemption of in-process untrusted native code.

#### 10.3.1. Define deadline clock and checkpoints

Monotonic source, checked duration, dispatch and long operation checkpoints, controlled clock tests.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 10.3.1.1. Use monotonic deadline source

No wall-clock jumps, checked duration and overflow.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.3.1.2. Define exact cancellation checkpoints

Dispatch, before host effect, loop/chunk and long operation boundaries.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.3.1.3. Use controlled clock in conformance

No flaky sleep-based deterministic deadline oracle.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 10.3.1.4. Document cooperative limits

Noncooperative adapter ineligible or isolated; no strict preemption claim without proof.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 10.3.2. Implement cancellation token propagation

Parent and host adapter, safe poll before work and after bounded chunk, no lost cancellation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 10.3.3. Define blocking host call policy

Adapter must enforce timeout/cancel or be ineligible; isolation worker for noncooperative targets.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 10.3.4. Implement bounded invocation scheduler

Concurrency cap, queues and fair policy, global memory/fuel constraints, no unbounded threads.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 10.3.5. Define reentrant call behavior

Explicit parent context or reject, inherited limits and grants, no independent authority escalation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 10.3.6. Define timeout outcome and effect visibility

Distinguish no-effect denial, partial/unknown external effects and completed invocation; no false rollback.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 10.3.7. Test deadline and cancellation

Controlled clock, long bigint loop, nested call, blocked adapter, cancellation race and cleanup.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 11. Capabilities, host effects and isolation

Module contract and independently verifiable requirements.

### 11.1. Capability model and authorization

Default deny for filesystem, network, shell/process, native loading, credentials and host memory. Pure execution still requires explicit call authorization. Declarations request permissions; only host policy grants.

#### 11.1.1. Define capability identity and typed scope

Operation, resource identity, allowed action and limits; no string wildcard implicit expansion.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.1.2. Define host grant representation

Nonserializable unforgeable host-issued token or immutable policy, invocation-scoped lifetime and issuer.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.1.3. Define effective grant intersection

Caller grant ∩ host policy ∩ function needs ∩ parent delegation, never union escalation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 11.1.3.1. Compute host and caller intersection

Operation/resource scope and limits; no broadening from declared metadata.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.1.3.2. Intersect parent delegation

Child receives only permitted subset, bounded shared resources.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.1.3.3. Preserve explicit denial on unknown scope

No implicit wildcard or fallback identity.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.1.3.4. Test non-escalation oracle

Parent denied operation stays denied to every descendant; adapter entry zero.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 11.1.4. Define preflight required capability checks

Reject missing mandatory grants before entering body/adapter; optional capability behavior explicit.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 11.1.4.1. Enumerate mandatory required capabilities

Include transitive effects and chosen target initialization needs.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.1.4.2. Check grants before invocation and instantiation

Missing mandatory operation denies before body or start function.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

###### 11.1.4.2.1. Deny before VM entry

Mandatory capability absent prevents first instruction dispatch.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

###### 11.1.4.2.2. Deny before module instantiation

WASM start function and native module initialization cannot run before authorization.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

###### 11.1.4.2.3. Verify zero loader and adapter calls

Independent counters confirm denial before loading or host effect.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


##### 11.1.4.3. Return stage-specific denial

No automatic alternate target after effects; no disclosure of credentials.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.1.4.4. Verify zero entry and zero effect

Instrument dispatcher/loader/adapter and compare counters independently.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 11.1.5. Define operation-time recheck

Scope, revocation and remaining budget before host effect; no metadata or verified artifact grants authority.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 11.1.5.1. Check actual operation and resource scope

Typed request validated against current invocation grant.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.1.5.2. Check revocation and resource ledger

Synchronize authorization and effect boundary; define revocation race contract.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.1.5.3. Reserve host operation work and output budget

Deny before adapter entry when requested operation cannot be bounded.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.1.5.4. Test wrong scope and revoked grant

Zero adapter calls, structured denial and no external resolution.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 11.1.6. Define delegation and attenuation

Callee receives subset only, deny confused-deputy and reentrant escalation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.1.7. Test denial zero-call oracle

Missing/wrong scope/revoked grant, nested escalation and loader/network counters all zero.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 11.2. Host operation boundary

Host adapters receive typed bounded requests, not arbitrary shell strings or native pointers. Baseline pure interpreter exposes no IO adapters.

#### 11.2.1. Define host adapter contract

Typed operation/result, scope validation, time/work/memory limits, cancellation and declared effects.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.2.2. Define resource identity resolution

Host owns canonical resource binding and safe handles; no ambient path/search environment.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.2.3. Enforce authorization before adapter entry

Denied request yields zero adapter calls and no side effects; trace proves order.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 11.2.3.1. Validate typed request before adapter

Size/schema and capability ID checked; malformed input never enters adapter.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.2.3.2. Authorize exact resource/action

Effective grant and policy, no string-derived ambient authority.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.2.3.3. Invoke only through gated host interface

No alternate dispatch route or fallback; bounded trace records order.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.2.3.4. Measure denial with independent counters

Adapter entry and side effects both zero on preflight failure.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 11.2.4. Define effect journal and result status

No-effect, completed, partial/unknown effect; do not claim rollback of external action.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 11.2.4.1. Distinguish no-effect from completed effect

Authorization failure before entry versus successful adapter result.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.2.4.2. Represent partial or unknown outcomes

Timeout/crash after entry may have effects; no false rollback.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.2.4.3. Require explicit retry contract

Idempotency tokens and host guarantees where supported; never blind repeat.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 11.2.4.4. Test effect before response loss

Report unknown outcome and no automatic fallback to different implementation.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 11.2.5. Define adapter error and exception mapping

Safe diagnostics, no secret leaks, traps and cleanup; validate returned typed values and sizes.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.2.6. Define asynchronous host operation boundary

Optional future explicit suspension with retained context and cancellation; no unbounded background work.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.2.7. Test host boundary adversarial cases

Forged capability, scope mismatch, revocation race, oversized response, adapter failure and effect counter.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 11.3. Trust and isolation strategy

Verification is not sandbox proof. In-process interpreter has no ambient host access by design; native target requires independent isolation/trust. No automatic dlopen, shell or network.

#### 11.3.1. Define threat model

Untrusted file, code, dependency and host response; trusted verifier/adapter/OS assumptions; side channels not automatically eliminated.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.3.2. Define isolation tiers

Pure interpreter, capability-limited WASM, isolated worker and explicitly trusted native; each capability independently admitted.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.3.3. Define worker protocol candidate

Bounded typed IPC, no inherited credentials/handles/environment by default, authenticated local endpoint and parent supervision.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.3.4. Define process resource limits

Memory/CPU/time/IO and OS-dependent enforcement; refuse target when guarantee unavailable.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.3.5. Define cleanup and crash containment

Worker crash/timeout releases resources, no host process corruption claim without evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.3.6. Define supply-chain and artifact trust

Digest pins establish identity not authorization; signature/trust policy optional reviewed, no auto downloads.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 11.3.7. Test isolation and failure evidence

Denied IO, worker crash, incompatible ABI, no host handle access and platform-specific limitations.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 12. Deterministic execution and optimization

Module contract and independently verifiable requirements.

### 12.1. Deterministic mode

Same verified bytes, exact arguments/captures, concrete dependencies and versioned policy yield specified logical result or deterministic error under supported pure subset. Wall time is separate.

#### 12.1.1. Define deterministic execution profile

Exact numeric operations, stable collection order, no ambient clock/random/network or locale.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 12.1.2. Define deterministic ordering

MAP/SET traversal and tie-breaking per approved canonical/typed identity, no hash iteration order leaks.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 12.1.3. Define explicit environmental inputs

Time/random/host response supplied as typed pinned inputs or denied; generation never ambient.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 12.1.3.1. Deny ambient clock and random access

Pure deterministic profile gets no implicit time, entropy or locale.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 12.1.3.2. Bind explicit typed environmental inputs

Pin values or approved recorded host responses and policy.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 12.1.3.3. Reject nondeterministic target or operation

No claim of strict deterministic execution if capability cannot enforce.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 12.1.3.4. Verify repeated invocation

Same exact inputs/deps/policy and semantic fuel produce same admitted result/error.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 12.1.4. Define deterministic cost and errors

Versioned semantic fuel, stable rejection precedence where specified, no scheduling dependence in pure result.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 12.1.5. Define float/platform reproducibility boundary

Strict mode only admitted numeric policy, explicit allowed variation or reject unsupported target.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 12.1.6. Define reproducibility manifest

Code/dependency digests, signature/context, arguments, captures, cost and policy revisions, target config.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 12.1.7. Test repeated and cross-target pure calls

Exact logical values and structured errors, raw bit policy where required; controlled clock separately.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 12.2. Caching and optimization correctness

Prepared/verifier/code caches cannot transfer authority, extend lifetimes or bypass budget. Optimization disabled initially; differential oracle required.

#### 12.2.1. Define immutable preparation and verifier cache keys

Content, dependency, type/IR version and policy assumptions; grants checked per call.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 12.2.1.1. Hash exact immutable code and signature

Include registry/schema context and bound implementation/dependencies.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 12.2.1.2. Include IR/verifier and policy revisions

Cache hit only when verification assumptions match.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 12.2.1.3. Do not cache grants as authorization

Every invocation receives fresh effective host grant and budget.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 12.2.1.4. Test changed dependency and revoked grants

Cache miss/reverify where needed; denial despite valid cached verification.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 12.2.2. Implement bounded cache eviction

Count retained bytes and handles, release unused artifacts, no unbounded attacker-controlled key growth.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 12.2.3. Define pure result memoization candidate

Exact inputs/closure/deps and deterministic policy; never cache effectful or time-dependent calls.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 12.2.4. Define optimization semantic charge preservation

Optimized execution charges approved logical work, same errors and effects, no skipped budget checkpoints.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 12.2.5. Define interpreter optimization candidates

Predecoded dispatch, compact value slots, native fast path, constant folding only safe and metered.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 12.2.6. Test cache invalidation and equivalence

Changed dependency, policy revocation, differing raw context, resource boundary and cold/warm results.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 13. Optional execution targets

Module contract and independently verifiable requirements.

### 13.1. WASM target — optional

WebAssembly validation, instantiation and execution are distinct. Embedding controls imports; instantiation can run start code, so authorize and budget before instantiation. No mandatory WASI or ambient imports.

#### 13.1.1. Define supported WASM version/features

Pin engine version, module features, memory/table limits and unsupported proposal policy.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.1.2. Validate exact module bytes and imports

Digest, engine validation, allowed exports/signature bridge and required imports; no instantiation during inspect.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.1.3. Define typed DDM ABI bridge

Exact arbitrary-width values via bounded byte buffers/handles, no lossy i64 conversion, checked offsets and copies.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.1.4. Define import capability gate

Explicit allowlist and scope, no ambient WASI, host call preflight and runtime rechecks.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.1.5. Enforce resource limits before instantiation

Bound fuel/work, memory/table growth, compile/instantiate cost, deadlines and start function effects.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 13.1.5.1. Validate resource policy before module instantiation

Start code may execute; check grants/imports and limits first.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 13.1.5.2. Bound compile and instantiate work

Separate preparation limits, memory/table/instance quotas and checked body size.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 13.1.5.3. Enforce execution fuel/deadline and host charges

Target-specific limits; reject policy if enforcement not supported.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 13.1.5.4. Test start-function denial and growth limits

No start/host effects before authorization, oversized memory/table fails safely.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 13.1.6. Define trap mapping and cleanup

Engine trap/resource/timeout, typed results validation and instance isolation, no unsafe fallback.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.1.7. Verify target equivalence and security

Same admitted pure corpus, unsupported import/feature, start-function denial, limits and zero adapter effects.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 13.2. Native target — optional and high trust

Native code cannot be made safe merely by checking a signature or counting VM instructions. Baseline refuses untrusted in-process native execution.

#### 13.2.1. Define ABI and platform compatibility

OS/arch/calling convention/runtime/library version and exact digest; metadata remains inspectable if incompatible.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.2.2. Define trust and selection policy

Explicit host authorization and allowlisted implementation, no automatic library discovery or loading.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.2.3. Define worker isolation for untrusted native candidate

OS process sandbox, bounded IPC/resources and no inherited ambient authority; refuse unsupported host.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 13.2.3.1. Specify isolation worker trust boundary

No inherited ambient credentials/handles by default, explicit allowed resources.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 13.2.3.2. Bound typed IPC and worker lifetime

Checked message size, timeout/cancel and OS-specific enforcement.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 13.2.3.3. Reject unsupported sandbox capabilities

No fall back to untrusted in-process native code.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 13.2.3.4. Test worker failure and isolation claims

Crash, timeout, denied operation and resource cap; report platform limitations.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 13.2.4. Define native ABI marshalling

Versioned bounded typed messages, no pointer from file, ownership and exception/crash boundaries.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.2.5. Define resource enforcement eligibility

Noncooperative code cannot promise instruction fuel; policy must accept supported OS limits or reject.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.2.6. Verify native adapter evidence

Wrong ABI/digest, worker crash/timeout, denied capability, same logical result and no in-process untrusted claim.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 13.3. Expression, external and remote targets

Each target independent admission; no network, shell or remote invocation without explicit host grant. Remote resource guarantees cannot be assumed.

#### 13.3.1. Define expression target grammar

Restricted pure expressions lowered to verified IR, no eval of host language strings, bounded parse.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.3.2. Define lazy function policy

Deferred explicit preparation/invoke, no execution on access or serialization, cache and cancellation rules.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.3.3. Define external adapter protocol

Explicit configured executable/service, typed request/result, trust, resource and failure policy; no arbitrary shell evaluation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.3.4. Define remote target identity and authorization

Explicit endpoint grant, authentication and version/digest binding, no implicit download/redirect.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.3.5. Define remote timeout and outcome semantics

Unknown result/effects, idempotency only with explicit contract, no blind retry or target fallback.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.3.6. Define policy eligibility

Reject target that cannot enforce requested determinism, capability or budget; no unsupported promise.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 13.3.7. Verify target-specific fixtures

Missing adapter, wrong identity, timeout, denied endpoint, oversized output, pure equivalence where eligible.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 14. Database and core interoperability

Module contract and independently verifiable requirements.

### 14.1. Database integration and computed values

DDM DB owns query/transaction/recovery; runtime owns explicit execution. Metadata inspection, recovery and schema open never invoke stored functions.

#### 14.1.1. Define DB function binding

Snapshot-bound catalog/function version, signature, dependency identities and permissions.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 14.1.2. Define pure computed field policy

Explicit query evaluation, no implicit evaluation on raw read, result schema and error policy.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 14.1.3. Define query UDF admission

Pure/deterministic/effect metadata, optimizer may reorder only proven safe, bounded per-query shared budget.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 14.1.3.1. Bind UDF identity and signature to query snapshot

Stable function/version/deps and schema revision, no implicit newest.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 14.1.3.2. Require pure deterministic effect contract for rewrites

Optimizer cannot reorder volatile or effectful calls without proof.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 14.1.3.3. Share query resource budget

Per-row and aggregate work bounded across invocations; cancellation propagates.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 14.1.3.4. Compare UDF query against independent result

Exact logical types, repeated plan and budget failure, no auto invoke during recovery.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 14.1.4. Define transaction-bound mutation extension

Host DB capability scoped to active transaction; effects staged under DB atomicity, no auto commit.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 14.1.5. Define rollback and external effect boundary

DB rollback does not undo arbitrary external side effects; reject such functions in atomic contexts unless reviewed contract.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 14.1.6. Define snapshot capture and plan invalidation

Old schema/function dependency retained or explicit rejection, no stale prepared plan.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 14.1.7. Test DB integration independently

Open/recovery zero calls, explicit UDF result, budget exhaustion, transaction abort and old snapshot.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 14.2. Schema, migration and interoperability

Runtime optional dependency; core can inspect and preserve supported metadata without linking execution engine.

#### 14.2.1. Define function metadata round-trip contract

Exact bounded descriptors and references preserved across core reader/writer, no execution.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 14.2.2. Define version migration behavior

Explicit function/IR/dependency revision, old reader optional preserve or required reject, no silent rewrite.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 14.2.3. Define schema defaults and validation boundary

Inert stored function references, explicit evaluation only under approved host policy, no validation side effect.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 14.2.4. Define application extension points

Public runtime API and typed adapters, no mandatory plugin system or auto-loading.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 14.2.5. Test core/runtime separation

Core-only build, unsupported implementation inspectable, explicit runtime missing and opaque preservation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 14.2.6. Publish cross-repository case mapping

Spec WD-030 and core §15.1, conformance §15.1, DB §15.3/18.1; exact versions and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 15. Public API and developer tools

Module contract and independently verifiable requirements.

### 15.1. Public API and handle lifetimes

Illustrative API inspect/prepare/verify/authorize/invoke; no ABI frozen. Public values use core normal access, not runtime-specific copies.

#### 15.1.1. Define inspection API

Metadata-only summary, no resolver or invocation side effects, typed errors.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 15.1.2. Define prepare and verify API

Explicit catalog and limits, immutable artifact, result ownership and trace.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 15.1.3. Define authorization and invocation API

Per-call host grant, policy, typed args and cancellation; no reusable implicit authority.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 15.1.4. Define result and error API

Typed value or structured failure, stage/context/resource counters and effect status.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 15.1.5. Define thread safety and handle lifetimes

Immutable verified artifact shareable if approved, invocation state isolated, stale handle rejects.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 15.1.6. Define optional C ABI/bindings

Versioned opaque handles, ownership and status, no exception crossing ABI, exact arbitrary-width values.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 15.1.7. Test public lifecycle

Invalid handles, concurrent pure calls, close/cancel, retained result and installed-package integration.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 15.2. Developer tools and observability

Tools never execute on inspect/disassemble/verify. Text assembler and symbolic mnemonics candidate; exact binary only after IR grammar approval.

#### 15.2.1. Implement metadata inspector CLI

Function registry/signature/dependency summaries, no auto resolve.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 15.2.2. Implement disassembler

Checked full decode, symbolic opcode/operands and safe offsets; unsupported bytecode diagnostic.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 15.2.3. Implement assembler candidate

Bounded parser, labels, exact typed constants and versioned output; no host-language execution.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 15.2.4. Implement verify command

Explicit body/signature/catalog inputs, verifier diagnostics and limits, no invoke.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 15.2.5. Implement run command

Explicit authorization/policy/args/budgets and target, default deny IO, no auto downloads.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 15.2.6. Implement structured tracing and metrics

Instruction/work/memory/depth/deadline, stage and host-call counters, bounded/redacted output.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 15.2.7. Test CLI and tooling

Exit codes, malformed body/text, no side effects during inspect/verify, exact typed results and help.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 16. Diagnostics and untrusted-input safety

Module contract and independently verifiable requirements.

### 16.1. Structured diagnostics and resource failures

Stage-specific errors distinguish invalid metadata, resolution, verification, denial, trap, resource exhaustion, cancellation and unknown external outcome. Stable numeric codes pending spec.

#### 16.1.1. Define stage and category taxonomy

Match approved core errors, stage-specific subcodes; no invented stable numeric assignments.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 16.1.2. Define source location model

Document/section/function/implementation identity, byte offset versus instruction ordinal and debug span.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 16.1.3. Define safe diagnostic details

Expected/actual logical type, dependency identity and resource counter, no credentials/capture contents by default.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 16.1.4. Define catchable versus terminal failures

Language-level typed errors optional; denial/integrity/resource/cancel not bypassable via handlers.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 16.1.5. Define error precedence

Only specified ordering normative; no fake exact offset for ambiguous failures.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 16.1.6. Implement boundary mapping

Core errors, verifier, host adapter, worker trap and cancellation converted to typed status.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 16.1.7. Test structured failures

Wrong signature, invalid target, denied capability, exhaustion and adapter crash; safe redaction.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 16.2. Malicious input and denial-of-service resistance

Use checked lengths before allocation and independent caps for parsing, resolution, verification and execution. No untrusted file execution.

#### 16.2.1. Define parser and metadata limits

Body/constants/locals/registry entries, depth, extents and decoded elements.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 16.2.2. Define resolver graph limits

Nodes/edges/version candidates and total work, cycle-safe traversal.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 16.2.3. Define verifier state limits

CFG blocks/edges, abstract stack/locals, worklist transfers and bytes; separate from runtime fuel.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 16.2.4. Define interpreter resource limits

Instructions/dynamic work, memory/output, call depth and deadline; shared across nested calls.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 16.2.5. Define host response and trace limits

Response size, logging and diagnostics bounded; no unbounded error strings.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 16.2.6. Define safe cleanup invariant

Failure releases reservations, grants/handles and frames; no cross-call residual mutable state.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 16.2.7. Test adversarial cases

Overflow, truncated body, giant constants, pathological CFG, deep recursion, hash collision and oversized result.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 17. Independent testing and performance

Module contract and independently verifiable requirements.

### 17.1. Independent conformance and test architecture

Test definitions are not observed results. Existing legacy fixture names remain stable and proposed. Independent expected bytes, abstract states and semantic values required.

#### 17.1.1. Build standalone runtime test harness

CTest/public API, deterministic fixtures, no core source internals; pinned versions.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.1.2. Build independent reference evaluator

Small pure subset using independent arbitrary precision, no production interpreter as sole oracle.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.1.3. Build independent IR byte and CFG worksheets

Exact approved grammar, instruction boundaries, abstract stack states and error locations.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.1.4. Build metadata and resolver tests

Pinned catalog, concrete dependency identities, missing/ambiguous/version/digest controls.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.1.5. Build verifier positive/negative matrix

Unknown/truncated instruction, invalid target, inconsistent join, uninitialized local and return mismatch.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.1.6. Build runtime differential matrix

Native/big, scalar/optimized, interpreter and eligible targets, exact typed values.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.1.7. Build property and fuzz tests

Bounded parser, resolver graph, verifier CFG and VM operation sequences; minimize seeds and record expected behavior.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.1.8. Publish reproducible conformance report

Exact spec/core/runtime/corpus pins, build/platform/target, policy, expected/observed and host counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 17.2. Capability, isolation and resource tests

Denial fixture success requires zero adapter entry/effect, not merely error code. Fault model and target enforcement explicitly reported.

#### 17.2.1. Build instrumented mock host adapters

Count entry, effect, resolver, loader and network requests independently.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.2.2. Test inspect/resolve/verify no-effect guarantees

Opening, metadata inspection and verification cannot dispatch body or host adapter.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.2.3. Test capability attenuation

Wrong scope, parent grant missing, revocation, nested/reentrant and forged token denial.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 17.2.3.1. Test absent capability and wrong scope

Denial before adapter entry, independent count zero.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 17.2.3.2. Test nested attenuation

Parent grant subset cannot be expanded by callee or reentrant call.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 17.2.3.3. Test revocation boundary

Define in-flight effect status, deny new operations, no stale cached authority.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 17.2.3.4. Test forged host token and unsupported target

Untrusted metadata not authority, no body/loader/adapter entry.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 17.2.4. Test fuel and dynamic work boundaries

C−1/C/C+1, loops, expensive integer and rejected allocation before work.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

##### 17.2.4.1. Test straight-line budget C−1/C/C+1

Exact expected counters, no uncharged operation on failure.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 17.2.4.2. Test backward branch fuel

Infinite loop trapped by shared budget; no zero-cost cycle.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 17.2.4.3. Test dynamic large integer and collection cost

Flat dispatch insufficient; charge size and preflight memory.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.

##### 17.2.4.4. Test nested budget and failed charge

No child reset/refund loophole, cleanup and fresh next invocation.

**Acceptance:** Record independent expected outcome, exact approved decision/version and actual boundary or failure evidence before checking.


#### 17.2.5. Test memory and depth boundaries

Reserve-before-allocate, root-frame convention, nested shared budget, cleanup and next call.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.2.6. Test deadline and blocked operation

Controlled clock, cancellation checkpoints, ineligible adapter and worker termination.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.2.7. Test isolation per optional target

WASM start/import, native worker crash, remote timeout/unknown outcome and no fallback after effect.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.2.8. Publish separate security and resource evidence

Counters, policy, platform, fault injection, observed results and limitations.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 17.3. Performance and memory benchmarks

Do not measure speed before correctness. Private runtime memory may optimize storage losslessly, but never changes DDM wire format or semantic charge rules.

#### 17.3.1. Define workloads and seeds

Straight line, branching, loops, nested calls, bigint widths, mixed packed values and host-free pure cases.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.3.2. Measure preparation and verifier separately

Decode/CFG/abstract transfer, cold/warm cache, retained/peak bytes and latency percentiles.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.3.3. Measure interpreter dispatch and arithmetic

Operations/sec, dynamic charges, native/big crossover and p50/p95/p99, exact result oracle.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.3.4. Measure memory and allocation overhead

Frames, stack, values, bigint capacity, scratch, artifact cache and RSS; no theoretical figure as measured.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.3.5. Measure cancellation responsiveness

Controlled checkpoints plus real scheduling observations, policy and target limits.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.3.6. Compare optional targets under matched guarantees

Same admitted semantics, resource and determinism profile, disclose startup/compile cost.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 17.3.7. Publish reproducible benchmarks

Commit, compiler, hardware, OS, target/provider, seeds, repetitions and raw results.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 18. Release and future compiler scope

Module contract and independently verifiable requirements.

### 18.1. Release, compatibility and optional compiler paths

No runtime implementation at baseline. First release pure interpreter only after independent gate; optional targets/compiler separate.

#### 18.1.1. Define release evidence manifest

Exact spec/core/runtime/conformance versions, supported IR/target/opcode/policy matrix and actual result links.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 18.1.2. Publish R1/R2 metadata and resolver gate

Inert inspection and zero-call counts, pinned dependencies, incompatible implementation.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 18.1.3. Publish R3 verifier gate

Independent decoded bytes/CFG/type state, malformed corpus and bounded verification.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 18.1.4. Publish R4/R5 execution gate

Wide-add, exact control flow, nested budget, denial zero calls, deterministic pure and deadline evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 18.1.5. Define old/new IR compatibility matrix

Required unknown rejects before dispatch, optional metadata safely bounded; explicit migration.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 18.1.6. Review optional frontend/compiler design

Typed source AST to approved IR, independent compiler/verifier, no bypass; JIT/AOT later with same semantics/budgets.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 18.1.7. Publish package only on owner approval

Build reproducibility, license, changelog, scope and known limitations; no automatic release/tag.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 19. Open runtime decisions

Unresolved decisions; all OPEN.

### 19.1. Persistent runtime decision register

All RTD decisions OPEN. Shared wire WD decisions remain in ddm-spec; runtime semantic and policy decisions must be reviewed and versioned.

#### 19.1.1. Resolve RTD-001 — Language, build and module architecture

Architecture §1.2; C++20/CMake and installed core candidate. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.2. Resolve RTD-002 — Runtime version and capability matrix

Architecture §1.1; Independent IR/ABI/cost schedule/version namespaces. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.3. Resolve RTD-003 — FUNCTION/FUNCTION_REF wire activation

Architecture §2.1,2.3; Spec WD-030; candidate historical IDs not active. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.4. Resolve RTD-004 — Function registry identity and scope

Architecture §2.1; Stable namespace/ID/version; display name not identity. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.5. Resolve RTD-005 — Signature and canonical type identity

Architecture §2.2; Arity, nullable, schema/custom context and equality. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.6. Resolve RTD-006 — Pinned versus constrained references

Architecture §2.3; Explicit version/digest binding and compatibility. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.7. Resolve RTD-007 — Implementation descriptor grammar

Architecture §3.1; Kind/version/content and effects. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.8. Resolve RTD-008 — Dependency constraint and catalog policy

Architecture §3.2; No ambient resolution, explicit graph and matching. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.9. Resolve RTD-009 — Deterministic target selection

Architecture §3.3; Eligibility, priority/ties, pre-effect fallback only. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.10. Resolve RTD-010 — Closure capture grammar

Architecture §4.1; Portable exact values, no native state. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.11. Resolve RTD-011 — Reference capture snapshot and lifetime

Architecture §4.1,4.2; Pinned/current explicit, stale target, DB binding. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.12. Resolve RTD-012 — Stack versus register/SSA machine

Architecture §5.1; Typed stack candidate, verifier and encoding tradeoff. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.13. Resolve RTD-013 — IR envelope and opcode allocation

Architecture §5.1,6.1; Exact versioned grammar after spec review. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.14. Resolve RTD-014 — Branch target and unreachable code

Architecture §5.1,7.2; Instruction ordinal/byte offset, structural validation. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.15. Resolve RTD-015 — Constant/local and initialization policy

Architecture §5.2; Exact types, bounds and definite assignment. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.16. Resolve RTD-016 — Instruction semantics and type effects

Architecture §6.1,6.2; Symbolic operations until approved table. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.17. Resolve RTD-017 — Abstract type joins and return validation

Architecture §7.2; Compatible stack, definite assignment, all reachable returns. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.18. Resolve RTD-018 — Verifier work and artifact sealing

Architecture §7.1–7.3; Independent limits, exact immutable binding. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.19. Resolve RTD-019 — Interpreter and call frame model

Architecture §8.1,8.2; Explicit frames, depth and return convention. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.20. Resolve RTD-020 — Integer arithmetic and width growth

Architecture §9.1; Exact INT/UINT, underflow/division/bitwise. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.21. Resolve RTD-021 — Decimal/float/temporal semantics

Architecture §9.2; Precision, rounding, deterministic profile. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.22. Resolve RTD-022 — Nested and special logical type operations

Architecture §9.3; Core exact types; COLOR/UUID/GRADIENT activation gated. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.23. Resolve RTD-023 — Versioned base and dynamic fuel schedule

Architecture §10.1; Charge before work and bounded bigint/collection. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.24. Resolve RTD-024 — Memory accounting and ownership

Architecture §10.2; Retained/peak/scratch, global and nested caps. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.25. Resolve RTD-025 — Depth and nested budget propagation

Architecture §8.2,10.1–10.3; Root counts, shared remaining budgets. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.26. Resolve RTD-026 — Deadline, cancellation and scheduling

Architecture §10.3; Controlled clock, blocking adapter eligibility. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.27. Resolve RTD-027 — Capability identity and scope

Architecture §11.1; Default deny, host-issued grants, no serialized authority. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.28. Resolve RTD-028 — Attenuation, reentry and revocation

Architecture §11.1; Intersection, no escalation, pre-effect recheck. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.29. Resolve RTD-029 — Host adapter and effect semantics

Architecture §11.2; Typed requests, zero-call denial, partial/unknown effects. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.30. Resolve RTD-030 — Isolation and trusted computing base

Architecture §11.3; Interpreter/worker/WASM/native tier and OS assumptions. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.31. Resolve RTD-031 — Deterministic mode and environmental input

Architecture §12.1; Pinned inputs/order/deps, time and RNG explicit. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.32. Resolve RTD-032 — Cache/optimization and metering

Architecture §12.2; Immutable cache keys, reauthorize, same charges. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.33. Resolve RTD-033 — WASM embedding and limits

Architecture §13.1; Validate and authorize before instantiation, no ambient imports. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.34. Resolve RTD-034 — Native ABI and isolation

Architecture §13.2; No untrusted in-process native baseline. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.35. Resolve RTD-035 — Expression/lazy/external/remote scope

Architecture §13.3; Explicit preparation, network grant and effect outcome. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.36. Resolve RTD-036 — DB UDF and transaction integration

Architecture §14.1; Explicit invocation, snapshot binding and shared budget. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.37. Resolve RTD-037 — Core-only preservation and migration

Architecture §14.2; No execution dependency; versioned compatibility. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.38. Resolve RTD-038 — Public API/ABI and ownership

Architecture §15.1; Opaque handles, no forged verified artifact. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.39. Resolve RTD-039 — Diagnostic taxonomy and trap policy

Architecture §16.1; Stage/error/source offsets, terminal policy failures. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.40. Resolve RTD-040 — Independent security/resource test oracle

Architecture §17.1,17.2; Zero-call counters, exact limits and independent fixtures. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 19.1.41. Resolve RTD-041 — Benchmark and release gate

Architecture §17.3,18.1; Observed reproducible evidence and authorization. Record selected option, alternatives, exact contract, compatibility, independent fixtures and evidence.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

## 20. Historical fixture and source traceability

Historical definitions only.

### 20.1. Original named fixture traceability

Original roadmap names preserved. A checked item means proposed case text exists; separate open leaf requires actual independently reviewed and executed evidence.

#### 20.1.1. Map proposed fixture inspect-reference

Legacy roadmap, R1: Opening and listing signature; resolver/loader/download/dispatch counts all zero. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.2. Approve and execute inspect-reference

Opening and listing signature; resolver/loader/download/dispatch counts all zero. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.3. Map proposed fixture missing-dependency

Legacy roadmap, R2: Explicit prepare against empty catalog; exact missing identity and constraint, body never entered. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.4. Approve and execute missing-dependency

Explicit prepare against empty catalog; exact missing identity and constraint, body never entered. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.5. Map proposed fixture incompatible-implementation

Legacy roadmap, R2: Wrong native ABI remains inspectable but cannot prepare. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.6. Approve and execute incompatible-implementation

Wrong native ABI remains inspectable but cannot prepare. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.7. Map proposed fixture ambiguous-function-id

Legacy roadmap, R1: Duplicate registry identity structural error. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.8. Approve and execute ambiguous-function-id

Duplicate registry identity structural error. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.9. Map proposed fixture verify-add

Legacy roadmap, R3: Typed two UINT args, ADD and RETURN verify; no host effects. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.10. Approve and execute verify-add

Typed two UINT args, ADD and RETURN verify; no host effects. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.11. Map proposed fixture invalid-instruction

Legacy roadmap, R3: Unknown opcode or truncated operand rejected at documented location. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.12. Approve and execute invalid-instruction

Unknown opcode or truncated operand rejected at documented location. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.13. Map proposed fixture invalid-target

Legacy roadmap, R3: Out-of-body or non-boundary branch rejected before dispatch. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.14. Approve and execute invalid-target

Out-of-body or non-boundary branch rejected before dispatch. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.15. Map proposed fixture inconsistent-join

Legacy roadmap, R3: Incompatible abstract stack at join rejects. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.16. Approve and execute inconsistent-join

Incompatible abstract stack at join rejects. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.17. Map proposed fixture invalid-return

Legacy roadmap, R3: Any reachable invalid return rejects, even if another branch valid. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.18. Approve and execute invalid-return

Any reachable invalid return rejects, even if another branch valid. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.19. Map proposed fixture wide-add

Legacy roadmap, R4: UINT255 + UINT1 = UINT256 exact logical value. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.20. Approve and execute wide-add

UINT255 + UINT1 = UINT256 exact logical value. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.21. Map proposed fixture denied-host-call

Legacy roadmap, R5: Missing grant yields denial and zero host adapter entries. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.22. Approve and execute denied-host-call

Missing grant yields denial and zero host adapter entries. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.23. Map proposed fixture instruction-boundary

Legacy roadmap, R5: C−1/C/C+1 checked before uncharged work. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.24. Approve and execute instruction-boundary

C−1/C/C+1 checked before uncharged work. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.25. Map proposed fixture nested-budget

Legacy roadmap, R5: Shared parent allowance exhausted inside callee. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.26. Approve and execute nested-budget

Shared parent allowance exhausted inside callee. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.27. Map proposed fixture large-value

Legacy roadmap, R5: Reject before disallowed bigint allocation; next call succeeds. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.28. Approve and execute large-value

Reject before disallowed bigint allocation; next call succeeds. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.29. Map proposed fixture deadline

Legacy roadmap, R5: Controlled clock at specified checkpoint, structured deadline error. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.30. Approve and execute deadline

Controlled clock at specified checkpoint, structured deadline error. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

#### 20.1.31. Map proposed fixture repeat-pure-call

Legacy roadmap, R5: Same pinned pure inputs/policy agree on result or deterministic error. Definition only.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.1.32. Approve and execute repeat-pure-call

Same pinned pure inputs/policy agree on result or deterministic error. Pin exact input bytes, spec/runtime/core revisions, policy, expected result, observed report and counters.

**Acceptance:** Record reviewed decision/version, independent expected outcome and actual evidence for the specified positive/boundary/failure cases. Keep open until verified.

### 20.2. Historical design source traceability

Preserve all numbered historical source sections and existing worked guidance. Checked means mapping, not approved grammar or implementation.

#### 20.2.1. Map DESIGN §37 — DDM Function System

[DESIGN.md L92–L204](DESIGN.md#L92-L204); modern architecture §2–4.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.2.2. Map DESIGN §38 — DDM-IR and Runtime

[DESIGN.md L205–L292](DESIGN.md#L205-L292); modern architecture §5–13.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.2.3. Map DESIGN §60 — Security and safe binary parsing

[DESIGN.md L293–L342](DESIGN.md#L293-L342); modern architecture §11,16,17.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.2.4. Map DESIGN §61 — Error model

[DESIGN.md L343–L388](DESIGN.md#L343-L388); modern architecture §16.1.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

#### 20.2.5. Map DESIGN §62 — Compatibility and versioning

[DESIGN.md L389–L417](DESIGN.md#L389-L417); modern architecture §1.1,14.2,18.1.

**Acceptance:** Named baseline documentation or fixture mapping observed; not new approval or execution.

## Historical material

DESIGN.md remains unchanged; the original roadmap is preserved under docs/ROADMAP-LEGACY.md. Existing examples and proposed fixture names do not constitute ratified bytecode or observed execution.
