# Information Passport — CP-15 Independent Audit

**Date:** 2026-09-27  
**Status:** CLOSED / NO NEW IN-SCOPE FINDING / LOCAL CANDIDATE NOT FROZEN.  
**Change policy:** CP-15 source and all historical checkpoint sources were not edited; the audit consists of a separately authored test file, results, and replay materials.

## Scope and baseline

Audit target: the CP-15 refusal of standard Python `copy.copy`, `copy.deepcopy`, direct state/reduction hooks, and `pickle` serialization paths for `PolicyState`; preservation of canonical registries and capability ownership after refusals. This is the bounded contract in `SPEC_CP15.md`, not a proof of complete Python-process isolation.

Freshly extracted input archives passed ZIP integrity checks. Original candidate suite: **884/884 PASS**; acceptance matrix: **36/36 matched**; original separate Local Challenge: **19/19 PASS**. The CP-15 manifest verified **166/166** entries and the historical CP-14 manifest **144/144**. An independent byte comparison of original CP-14 ZIP payload against CP-15's archived historical files found **145/145 unchanged**.

## Independent methodology

A new test file was authored separately from the candidate and prior Local Challenge; it does not modify `cp15.py` or stored test expectations. Checks covered:

- Direct `__copy__`, `__deepcopy__`, `__reduce__`, `__reduce_ex__`, and `__getstate__` denial paths and stable error codes.
- All supported local pickle protocols, both top-level and five nested data representations, including a `deque` and nested dictionary/list.
- Standard deep copying through the corresponding nested containers.
- A populated policy with an actual local issued receipt, verified provenance, and consumed one-time use; failed copy/pickle must preserve *both value and identity* of registries and must not reopen use or release the enrollment capability.
- Follow-up legitimate authorized read, `pickle.Pickler` streaming use, uninitialized object, subclass inheriting the guards, concurrent denied operations, and normal capability reuse after real owner collection.
- Three explicitly labeled observations that are not passed off as new security protections.

**Independent result: 65/65 PASS** = 62 contract controls + 3 observations. No new false provenance establishment, altered use history, or unauthorized capability release was found in these tested paths. This is not a measured failure probability in a real deployment.

## Observations

- **O-CP15-01 (historical):** Original CP-14 still reproduces its documented shallow-copy behavior, with its files preserved.
- **O-CP15-02 (expected):** A shallow copy of an outer container may retain a reference to the *same* policy object. This is not a clone or second owner.
- **O-CP15-03 (out of scope):** Code possessing direct access to the in-process private attribute dictionary can inspect internal state. No general sandbox or isolation claim is justified.

No new **in-scope** finding emerged from the 62 independent control cases. No CP-16 change request arises solely from this audit.

## Limitations and next decision

The model remains an in-memory local synthetic prototype. This audit did not test untrusted same-process code with arbitrary attribute mutation, monkey-patching, custom serializers, direct `__new__` with forged state, production authentication, external read evidence, durable storage, or cross-process ownership. Signing a locally constructed receipt does not prove a production system A emitted that receipt.

Preserve CP-15 as an unmodified **LOCAL CANDIDATE**, independent of frozen Operator Wrapper v1.23, CFC Anchor 0.2.90rc1, and prior HAWM/Mason/Adeeb results. The useful next management milestone is a consolidated evidence-and-limitations handoff for external technical review, not an automatic CP-16 implementation.