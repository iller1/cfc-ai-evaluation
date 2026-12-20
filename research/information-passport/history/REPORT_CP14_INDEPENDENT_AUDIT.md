# Information Passport — CP-14 Independent Audit

Date: 2026-09-27. Disposition: **CLOSED WITH BOUNDARY FINDING**. CP-14 remains a local candidate, unmodified and not integrated.

## 1. Scope and evidence

The original CP-14 Candidate and Local Challenge ZIP files were copied to an isolated audit directory. Both passed ZIP integrity checks. The original CP-14 manifest validated **144/144**, the historical CP-13 manifest **132/132**, and the Local Challenge manifest **3/3**. The unmodified CP-14 suite passed **777/777**, its acceptance matrix reported **20/20**, and the original separate Local Challenge passed **19/19**. The independently authored audit suite passed **51/51**: 46 positive/negative contract controls and five explicitly named observational checks. Observational PASS means that a boundary/limitation was reproduced, not repaired. See the accompanying logs and tests.

## 2. Contract controls

The new suite retests exact object-identity reservation, fail-before-publication duplicate rejection, invalid-token validation, once-only initialization precedence, two kinds of concurrent creation, garbage-collection release, strong-policy-owner retention, preservation of a signed receipt and use journal after a denied duplicate, and separation of the historic CP-13 observation. None of the 46 defined controls deviated from its expectation.

## 3. Finding B-CP14-01: shallow-copy construction bypass

CP-14 tracks capabilities for instances entering via guarded `PolicyState.__init__`, using a class-level registry of weak policy references and strongly-held capability identities. The standard Python `copy.copy(policy)` path creates a new `PolicyState` instance without calling the protected initializer. The clone preserves the **same** administrative capability and shallow-shares the lock and mutable registry dictionaries, but it is not recorded as the owner of that capability.

Three tests reproduce separate implications:

1. A copy and its original are two simultaneous `PolicyState` objects with the identical administrative capability, while the copy has no entry in the ownership index.
2. Removing/collecting the original leaves the copy alive, but a further ordinary `PolicyState(enrollment_admin=cap)` is accepted with the same capability because the weak registry's only recorded owner is gone.
3. The copy can execute a trusted `enroll_source` operation against a shallow-shared registry, resulting in the original and copy having different scalar `_epoch` values. This is a model-state divergence; no signed receipt forgery or agent-origin attack was demonstrated.

**Classification:** trust-boundary / construction-path coverage finding. It tests a standard-library operation by same-process code possessing a policy reference. It is not a proven attacker exploit through the untrusted passport input, nor a violation of the narrower promise that two successful calls to the protected constructor cannot reserve one live token. It does challenge any broader claim that *all* simultaneously live `PolicyState` instances always have distinct administrative capabilities.

**Disposition:** Do not rewrite the historical CP-14 claim or results. For a separately authorized future iteration, explicitly decide whether instances must be non-copyable (e.g., test `copy.copy`, `deepcopy`, serialization and reconstruction paths), or narrow the documented guarantee to guarded construction only. The model is not an isolation boundary against arbitrary trusted code in the same interpreter.

## 4. Other observations

A private `_enrollment_admin` field remains readable by same-process code, a previously acknowledged boundary. `copy.deepcopy` currently raises on the embedded `RLock` rather than creating a clone; this is not a formal no-copy policy and is not counted as protection. The weak-reference lifetime/cleanup behavior observed in the normal constructor path remains consistent with the contract.

## 5. Limitations

Synthetic, in-process tests only. No remote source, authentication of a human administrator, cross-process uniqueness, persistence, external key custody, formal verification, or exhaustive concurrency proof. Test results are not production reliability or false-accept statistics. No prior frozen CFC/HAWM baseline or Mason/Adeeb comparison was modified or rerun.

## 6. Next checkpoint

Stop after this report. CP-14 candidate and archives remain unchanged. CP-15 is **not** started. If future work is approved, isolate copy/reconstruction semantics from ordinary administrative token reservation and run independent tests again before making any stronger lifecycle claim.