# CP-15 specification — explicit policy clone/reconstruction denial

Date: 2026-09-27. Status: CANDIDATE / NOT FROZEN.

## Motivation and scope

CP-14 audit finding B-CP14-01: `copy.copy(policy)` could produce a second `PolicyState` without entering the constructor or administrative-capability reservation registry. The copy shared mutable registries; after the original owner was garbage-collected, the capability could be reserved by yet another new policy while the copy remained live.

CP-15 restricts *standard-library paths* on the CP-15 policy instance, not arbitrary hostile Python code. No change to receipt schema, Ed25519 implementation, authorized read, source enrollment, verification states, or the frozen CFC/HAWM baseline.

## Contract

1. `copy.copy(policy)` and `copy.deepcopy(policy)` raise `GrantError('POLICY_COPY_FORBIDDEN')`. They never create a second policy through their supported dispatch path.
2. `pickle.dumps(policy, protocol=p)` for each Python-supported protocol, and standard nested pickle traversal, raise `GrantError('POLICY_SERIALIZATION_FORBIDDEN')`; `__reduce__`, `__reduce_ex__`, and `__getstate__` explicitly refuse state export for this purpose.
3. A denied operation does not change any policy registry, lock, epoch, enrollment, administrative-capability binding, request authority, receipt provenance, or already consumed use.
4. After denial, the owner remains live with its capability reserved; valid follow-up issuance and verification continue. Normal capability reuse is still allowed after the last policy owner is genuinely unreachable and collected, within CP-14's single-interpreter model.
5. A shallow copy of an **outer container** that merely holds a reference to `policy` may succeed, but must refer to the original instance (`is`), not a clone.
6. Historic CP-14 observations remain historical facts and its original files remain byte-for-byte unchanged.

## Implementation

`cp15.PolicyState` inherits the CP-14 constructor and reservation model and adds nonmutating `__copy__`, `__deepcopy__`, `__reduce_ex__`, `__reduce__`, and `__getstate__` methods raising stable errors. The constructor registry and trust-critical code are otherwise unchanged.

## Acceptance

Run the unchanged prior regression, retargeted CP-12/13/14 compatibility tests, new CP-15 contract tests, a separate Local Challenge, deterministic acceptance matrix, SHA-256 manifest and a clean-extraction replay. Test observation count is not a production metric.

## Out of scope

Arbitrary `__new__`, mutation of `vars(policy)`, direct private memory access, malicious redefinition/monkey-patching of class methods, custom third-party serializers, cross-process identity, real administrator authentication, key custody, durable event stores, remote source attestation, production integration, Mason/CASE 001 and RIDI/Adeeb historic result changes.