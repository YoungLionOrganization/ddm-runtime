# DDM Runtime

DDM can store a reference to a function alongside ordinary data. Opening a record containing that reference should let a reader inspect the function's identity, signature and dependencies. Running the function requires a separate call, an authorized implementation and a resource budget.

This repository owns the proposed Function Registry and dependency-resolution behavior, DDM intermediate representation (DDM-IR) verifier and execution engine. It currently contains design documents. No runtime binary, public execution API or conformance results have been released here.

## How a call would work

Consider a record that refers to an integer function named `add`. Opening the record exposes the reference. An application that chooses to call it resolves the bound identity and version, selects an implementation allowed by host policy, and checks its code and argument types. With the draft arithmetic rules, a verified call that adds `UINT(255)` and `UINT(1)` returns the logical value `UINT(256)`. The stored width of the first argument does not constrain the result. The examples in the design are proposals pending decisions on instruction encoding and execution policy.

## Where to start

- Read the [master runtime architecture](ARCHITECTURE.md) and [open decisions](docs/OPEN-DECISIONS.md).
- Read the [technical design](DESIGN.md) for registry fields, function references, closure captures and DDM-IR semantics.
- See the [granular runtime roadmap with exact architecture line ranges](ROADMAP.md) for milestones, proposed test cases and the evidence required for a release.
- Use the [contribution instructions](AGENTS.md) when changing a runtime contract.

The shared format specification owns wire-level decisions. The core reader owns parsing, and the conformance repository owns reusable test vectors. Runtime development is Phase 10 of the program. Early specification work defines how a reader can preserve and inspect function metadata before a runtime is available. [Program roadmap](https://github.com/YoungLionOrganization/ddm-spec/blob/main/ROADMAP-PROGRAM.md) · [Core reader](https://github.com/YoungLionOrganization/ddm-core) · [Conformance suite](https://github.com/YoungLionOrganization/ddm-conformance)

## License

This revision is licensed under the [GNU Lesser General Public License v3.0 only](LICENSE) (`LGPL-3.0-only`), except where separately noted. The LGPL incorporates the [GNU GPL v3](COPYING). Include both texts when redistributing this project.
