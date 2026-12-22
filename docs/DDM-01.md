# DDM-01-R · Inspection boundary (14.2.5–6)

There is no production runtime adapter here. The independent
[executable fixture](../tools/test_lazy_boundary.py) at `ffa9601`
models inspection only. It keeps an immutable opaque payload, checks a
snapshot owner by identity and spends one shared inspection unit before
examining a handle. The unit is a fixture choice. Core tracks bytes,
live allocations and reference steps through OperationContext. A retained
core view keeps its backing through eviction. A handle presented against
a different owner is stale for this operation. Eviction alone does not
make the bytes stale. A caller must explicitly enter preparation to
request any runtime service.

The [spec table](https://github.com/YoungLionOrganization/ddm-spec/blob/6880a56/docs/LAZY-ACCESS.md),
[observations](https://github.com/YoungLionOrganization/ddm-conformance/blob/ff528fe57eed158a0233d7d055cf8409c39adc12ce5736d1b21c23c15dcc88bf/docs/DDM-01.md)
and [core](https://github.com/YoungLionOrganization/ddm-core/tree/835610499b65a149958c4670fcc023f30d4d747eada6ba4ca20c6e20b9de8497)
identify the compatible inputs. Local Python execution of
`python3 tools/test_lazy_boundary.py` passed all four subcases.
Each row gives observed counts in invocation, code load, host call order.

| Case | Core adapter operation | Expected and observed inspection | Calls |
|---|---|---|---|
| LA-early | LazyReader field 1 | Ali preserved as opaque metadata, runtime missing | 0 / 0 / 0 |
| LA-missing | resolve_reference to absent section 2 | unresolved without loading | 0 / 0 / 0 |
| LA-context | resolve_reference with another container's origin | stale | 0 / 0 / 0 |
| LA-budget | third hop after two permitted steps | resource limit | 0 / 0 / 0 |

The core-only CMake build and `tests/lazy.cpp` cover ownership in
test_lazy_views, test_shared_metadata_budget and test_lazy_sections.
The Python fixture models their inspection consequences without linking
core. No function grammar, execution support or production integration
is claimed. WD-030 and RTD-003/011/032 remain open.
