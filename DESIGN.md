# ddm-runtime design requirements and engineering notes

The worked guidance below expands the architecture brief for this component. The numbered sections that follow preserve its requirements, examples and draft alternatives. Consult the [decision report](https://github.com/YoungLionOrganization/ddm-spec/blob/main/DECISIONS.md) before treating a proposed allocation or encoding as stable.

## From a stored reference to a verified call

The following design notes propose a first DDM-IR execution target. Operation names, traces and argument lists illustrate behavior. Wire encodings, stable error numbers, version selection and interpreter interfaces still require specification decisions.

| Stage | Inputs | Result on success | Example failure |
| --- | --- | --- | --- |
| Inspect | Parsed registries, a FunctionRef and document context | Logical declaration, available implementations and declared dependencies | Duplicate identity under the registry's uniqueness rule |
| Resolve for a call | Reference binding, requested implementation policy and a host-provided dependency catalog | One compatible implementation, its concrete version and bound dependency identities | Required dependency absent or digest mismatch |
| Verify | Selected IR body, its signature, supported instruction-set version and verifier limits | Verified body tied to specific code and declarations | Unknown required instruction, invalid branch or inconsistent type |
| Authorize | Requested operation, effective host grant and resource policy | Invocation context scoped to these grants and limits | Required capability absent |
| Invoke | Verified body, checked arguments and invocation context | A typed DDM value or a structured failure | Resource allowance exhausted |

An error stops that call at the indicated stage. Reading a dataset can succeed when it contains a reference to a function that the host cannot execute. A reader presents enough metadata to explain that distinction. A structurally invalid registry remains subject to the format's ordinary validation rules.

### Identity, binding and closure captures

Consider a logical function named `scale` with the signature `(INT, INT) -> INT`, two implementations and a closure that captures the second argument as `INT(3)`. The display name can assist a person in inspecting the document. Resolution needs the registry scope, function identity and version binding. A pinned reference must continue to identify the same declaration if an unrelated library also provides a function named `scale`.

A capture by value contains a DDM value. A capture by reference additionally needs rules for identity, lifetime and the document or snapshot in which the target is resolved. For example, a closure saved against an older database snapshot may reference a record that has since changed. The specification must settle whether resolution uses the saved snapshot, uses an explicitly chosen current snapshot, or fails when the binding is unavailable. A portable closure cannot recover a producer's process-local pointer or ambient host credentials.

An implementation descriptor should record its kind and version and the properties needed for its selection. Native code may require specific platform, architecture and ABI matches. A DDM-IR body depends on an instruction-set version. A dependency constraint can match several locally available versions. The resolver's proposed output includes the concrete selection and any content identity required by the declaration. A reproducible invocation needs a record of that selection. An empty or ambiguous set of eligible implementations needs a specified outcome. Conformance tests should exercise both cases.

### Verifier walkthrough

For one candidate stack-based representation, the following instruction names are symbolic. Here `ADD` accepts two UINT values, and `RETURN` consumes a value of the declared result type.

| Step | Instruction | Abstract stack after instruction |
| --- | --- | --- |
| Entry | Function signature `(UINT, UINT) -> UINT` | Empty |
| 0 | `LOAD_ARG 0` | `[UINT]` |
| 1 | `LOAD_ARG 1` | `[UINT, UINT]` |
| 2 | `ADD` | `[UINT]` |
| 3 | `RETURN` | Terminal path carrying a UINT result |

A verifier can first decode the instruction stream and record its boundaries. Operand indices must exist and the encoded body must be complete. For control flow, a branch destination identifies a valid instruction boundary inside the body. A second pass checks the abstract operand state at each reachable instruction. If paths arrive at the same addition with operand states `[UINT, UINT]` and `[UINT]`, the second path lacks an operand. Reject the body before any invocation. For a register machine the equivalent case reads a register that one predecessor has never initialized.

The verifier also needs a bounded worklist and size limits on bodies, signatures, constants and control-flow state. Reaching a verifier limit is distinct from executing a function that consumes its invocation budget. Decisions still needed include handling unreachable code, valid type joins, register versus stack representation and the diagnostic location for each failure.

### Host authority and implementation selection

Capability declarations make a function's needs inspectable. The host supplies the grant for a particular call. If a selected implementation needs file access, metadata inspection alone cannot grant it. A proposed scoped grant could describe a read operation on a particular resource. Whether such resource scopes and delegation are part of the interchange format remains open.

| Operation | Default behavior | Evidence needed to enable it |
| --- | --- | --- |
| Pure IR arithmetic | Available to an explicitly authorized call within its budget | Verified body, type-correct inputs and supported semantics |
| File, network or other host operation | Denied without a matching grant | Matching scope and an adapter that enforces the grant before effects occur |
| Native, external or remote invocation | Requires a compatible, authorized adapter | Platform and dependency checks plus an enforceable policy for that target |
| Nested call | Subject to the parent's effective restrictions | Callee's requirements fit the available grant and shared resource limits |

For a call that requires a denied operation, the acceptance oracle records the denial and an adapter entry count of zero. The same file remains available for inspection. For a target that cannot enforce a requested budget or deterministic policy, preparation must explain why the target is ineligible. Specify whether another eligible implementation may be selected before starting the call. Retrying with a different implementation after a host effect may duplicate that effect, so fallback after execution begins needs an explicit contract.

### Resource accounting and reproducibility

A narrow first execution target can expose a single interpreter entry point that accepts verified code, typed values, grants and limits. An implementation may reserve memory before it grows the operand stack, allocates a collection or expands an arbitrary-precision integer. The charge model must specify which live bytes count, when charges are released and how nested calls share accounting.

| Resource | Boundary experiment | Acceptance observation |
| --- | --- | --- |
| Instruction allowance | Run a straight-line program whose approved cost is C with allowances C−1, C and C+1 | The first call exhausts its budget before uncharged work. The other two finish with the expected result. |
| Memory | Add two UINTs whose result crosses the configured allocation boundary | Success preserves the complete logical value. Exhaustion reports a limit before a disallowed allocation. |
| Recursion | Run chains immediately below, at and above the approved depth | The over-limit call stops before entering an extra frame. Define whether the root frame counts. |
| Deadline | Use a controlled clock that crosses the deadline at a documented check point | The call stops at the required check and exposes the exhaustion category. A subsequent call starts with fresh limits. |

Instruction counts alone cannot bound the cost of arithmetic on large integers. For the arithmetic subset, publish maximum operand and result sizes or a charge formula that accounts for their sizes. The specification should state whether rejected work is charged and whether resource exhaustion makes any earlier host effects visible.

A deterministic-mode report should identify the function, implementation bytes, concrete dependencies, arguments, policy and resource configuration. A pure call to add `UINT(255)` and `UINT(1)` should produce `UINT(256)` across supported targets. Deadline behavior depends on time and scheduling. Record clock assumptions and use a controlled clock for repeatable deadline fixtures. Other unresolved inputs include randomness, host time, external responses and order of collection traversal.

### Diagnostics and proposed evidence format

A diagnostic needs enough context to distinguish file structure, resolution, verification, authorization and invocation errors. When available, include document or section identity, function identity and bound version, dependency identity, instruction location and the expected and observed condition. Distinguish a byte offset in the enclosing file from an instruction index within a function. A runtime can include safe resource counters without exposing captured data, credentials or host memory. The shared error taxonomy proposes categories such as `TYPE_MISMATCH`, `RESOURCE_LIMIT` and `EXECUTION_DENIED`. Stable stage-specific mappings remain open.

A release report for the proposed `denied-host-call` fixture would identify the case and the immutable fixture digest, specification revision, verifier and runtime commits, target, chosen implementation, declared capabilities, supplied grants and resource settings. Record the expected stage and result, the observed diagnostic, adapter call count and a link to the runner output. A case is reproducible when an independent reviewer can identify the exact input and policy, run it and compare those outcomes. The examples in this section are planned evidence, with no recorded execution results yet.

### Decisions required before publishing runtime compatibility

| Decision | Interoperability question | Fixture to resolve it |
| --- | --- | --- |
| Function identity and version binding | What happens when two versions or two registries contain the same display name? | Resolve a pinned reference after adding a same-named declaration. |
| Implementation selection | How do priority, digest requirements and unsupported policies affect selection? | Offer native and IR implementations when only the IR target can enforce the requested limit. |
| Closure captures | How do captured references resolve across snapshot change or deletion? | Invoke a saved closure after the referenced record changes. |
| Verification model and versioning | Which state joins are permitted, and how does an older verifier handle a required new opcode? | Provide an incompatible control-flow join and a body requiring a newer instruction version. |
| Resource and capability propagation | What does a nested call inherit, and how is work charged across the boundary? | Exhaust the caller's remaining budget inside a callee and request a capability absent from the parent grant. |
| Deterministic mode and failures | Which forms of host input, diagnostics and resource exhaustion participate in reproducibility? | Repeat a pure call on two targets and run a controlled-clock case independently. |

Record approved cross-repository behavior in the [specification decision log](https://github.com/YoungLionOrganization/ddm-spec/blob/main/DECISIONS.md) and link each corresponding versioned case from the [runtime roadmap](ROADMAP.md).

---

# 37. DDM Function System
DDM must be able to store portable behavior definitions alongside VALUEs when needed.

The function system must be independent of any particular programming language's callable representation.

Evaluate these function categories:

```text
UniversalFunction
IRFunction
WASMFunction
NativeFunction
ExternalFunction
ExpressionFunction
LazyFunction
RemoteFunction
FunctionRef
```

Distinguish the logical function type, implementation type, and execution policy.

## 37.1. Function Registry

A function must be able to carry the following metadata:

```text
FUNCTION_ID
FUNCTION_NAME
FUNCTION_VERSION
PARAMETERS
RETURN_TYPE
SIGNATURE
IMPLEMENTATION_COUNT
DEPENDENCIES
CAPABILITIES
EXECUTION_POLICY
```

It must be possible to store implementations of one function in multiple programming languages.

Example:

```text
FUNCTION: add

SIGNATURE:
    a: INT
    b: INT
    return: INT

IMPLEMENTATIONS:
    DDM-IR
    C++
    Rust
    WASM
```

The runtime may select an implementation it supports and has authorization to execute.

All implementations of a function must meet the same logical contract.

Do not assume that language-specific native code runs on every platform.

## 37.2. Dependency Registry

It must be possible to declare function dependencies.

```text
LANGUAGE
LANGUAGE_VERSION
RUNTIME
LIBRARY
LIBRARY_VERSION
ABI
PLATFORM
ARCHITECTURE
RESOURCE_REFERENCE
CONTENT_HASH
```

Dependencies may use version constraints when needed.

Opening a file must never automatically download dependencies from the internet or execute them.

## 37.3. FunctionRef

A FunctionRef must avoid storing the entire function again at each use.

```text
FUNCTION_REF -> Function Registry entry
```

A RECORD field, a LIST item, a computed schema field, or another function may carry a FunctionRef.

Define precise rules for FunctionRef identity and version binding.

## 37.4. Closure

A closure may carry:

```text
FUNCTION_REFERENCE
CAPTURED_VALUES
CAPTURED_REFERENCES
CAPTURE_MODE
```

The captured environment must consist of portable DDM VALUEs.

Never serialize arbitrary native memory pointers or process-local state.

---

# 38. DDM-IR and Runtime
Develop DDM-IR as a language-independent intermediate representation.

Universal functions must follow the same logical rules across platforms.

Example:

```text
FUNCTION add(a: INT, b: INT) -> INT

LOAD_ARG 0
LOAD_ARG 1
ADD
RETURN
```

Evaluate these opcode categories:

```text
CONSTANT
LOAD
STORE
ARITHMETIC
COMPARISON
BOOLEAN
BITWISE
CONTROL_FLOW
CALL
RETURN
COLLECTION
RECORD
REFERENCE
CONVERSION
ERROR_HANDLING
```

The runtime must support arbitrary-precision integer operations.

Example:

```text
UINT(255) + UINT(1) = UINT(256)
```

The physical width must be able to grow automatically.

The runtime must provide:

- Bytecode verification.
- Type checking.
- Stack or register validation.
- Instruction budget.
- Memory budget.
- Recursion limit.
- Execution deadline.
- Capability enforcement.
- Dependency validation.
- Deterministic execution mode.
- Error handling.

File parsing and function execution must be separate stages.

Default behavior:

```text
OPEN FILE:
    Parse only.

EXECUTE FUNCTION:
    Explicit authorization required.
```

By default, DDM functions must have no access to:

```text
File system
Network
Shell
Process spawning
Native library loading
Credentials
Host memory
```

Grant permissions through an explicit capability model and enforce them in the runtime.

---

# 60. Security and safe binary parsing
The DDM parser must be able to open untrusted files.

Provide safeguards against the following risks.

```text
Integer overflow
Buffer overflow
Out-of-bounds read
Out-of-bounds write
Use-after-free
Malformed header
Invalid widths
Corrupt lengths
Invalid offsets
Overlapping sections
Invalid UTF-8
Invalid type IDs
Duplicate registry IDs
Recursive nesting attacks
Cyclic reference attacks
Decompression bombs
Excessive allocation
Hash collision denial of service
Malformed bytecode
Untrusted function execution
```

Every parser must check lengths and resource limits before allocating memory.

Cycles are valid in a reference graph. Traversal and materialization algorithms must handle them safely.

The following default limits must be configurable.

```text
Maximum file size
Maximum logical value length
Maximum allocation
Maximum nesting depth
Maximum registry entries
Maximum decoded elements
Maximum decompression ratio
Maximum runtime instructions
Maximum function recursion
```

Return a clear, structured error when a limit is exceeded.

---

# 61. Error model
DDM must use a structured error system.

Example categories

```text
INVALID_MAGIC
UNSUPPORTED_VERSION
UNSUPPORTED_PROFILE
UNSUPPORTED_ENCODING
INVALID_HEADER
INVALID_WIDTH
INVALID_LENGTH
TRUNCATED_INPUT
INVALID_OFFSET
TYPE_MISMATCH
SCHEMA_VIOLATION
WIDTH_OVERFLOW
REFERENCE_ERROR
CHECKSUM_MISMATCH
RESOURCE_LIMIT
UNSUPPORTED_FEATURE
EXECUTION_DENIED
TRANSACTION_CONFLICT
DATABASE_CORRUPTION
```

Where possible, error metadata must include the following information.

```text
Error code
File offset
Section ID
Field ID
Schema ID
Expected value
Actual value
Context
```

Malformed data must never cause undefined behavior.

Distinguish parser errors, recoverable database errors, and fatal corruption errors.

---

# 62. Compatibility and versioning
Keep these version categories separate.

```text
Specification version
Profile version
Schema version
Physical layout version
Encoding version
Runtime version
Database format version
```

An older reader must be able to skip a new optional feature safely.

A reader must reject an operation that requires an unknown feature.

The specification must define the behavior for an unrecognized new Type ID.

An unknown VALUE may be preserved as opaque bytes when necessary. An application that does so must not claim to understand its contents.

The converter must never silently discard unknown fields.

Registry extensions must carry explicit framing and length information.

Use reserved IDs only for their designated purposes.

---
