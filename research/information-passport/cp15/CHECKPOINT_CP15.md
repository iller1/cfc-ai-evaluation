# CHECKPOINT CP-15 — explicit non-copyable policy lifecycle

Date: 2026-09-27. Status: **LOCAL CANDIDATE / NOT FROZEN / NOT INTEGRATED**.

## Question and decision

Respond only to independent CP-14 audit finding B-CP14-01: a standard shallow copy of a policy bypassed its constructor and therefore its administrative-capability ownership registry. Chosen contract: explicitly deny ordinary `copy.copy`, `copy.deepcopy`, and Python stdlib pickle serialization of a CP-15 policy rather than silently narrowing the CP-14 promise. No new cryptography or receipt schema.

## Change set

One new runtime module, `cp15.py`, based on the unchanged CP-14 module. `PolicyState` adds refusal methods `__copy__`, `__deepcopy__`, `__reduce_ex__`, `__reduce__`, `__getstate__`; normal copy/deepcopy raise `POLICY_COPY_FORBIDDEN`, pickle/reduction/state extraction raise `POLICY_SERIALIZATION_FORBIDDEN`. These methods do not mutate the original. Historical files are retained. Target tests and separately retargeted compatibility tests are new files, not edits to historic tests.

## Local results

- Original CP-14 suite in fresh working extraction: **777/777 PASS**.
- Original CP-14 acceptance: **20/20**; original independent audit: **51/51**; original Local Challenge: **19/19**.
- CP-15 combined suite: **884/884 PASS** (777 historical + 86 retargeted compatibility + 21 targeted CP-15 tests).
- CP-15 acceptance: **36/36** (14 positive, 21 negative and one labelled historical observation).
- Separately authored CP-15 Local Challenge: **19/19 PASS**. Its two labelled observational checks do not claim new security protections.
- CP-15 acceptance JSON reproduced byte-for-byte after a second run.
- Original CP-14 ZIP contains **145** file entries; all 145 copied files are identical byte-for-byte in CP-15 (zero missing or altered). The prior `MANIFEST_CP14.sha256` validates all **144** records. (The manifest itself is the extra file.)

## What did tests establish?

The standard shallow and deep copy entry points refuse an active CP-15 policy; pickle protocols and supported nested reconstruction paths refuse export; refusals do not change the owner's registries, capability reservation, authorized reads, established provenance or one-time use. A shallow copy of an *outer container* correctly retains the same policy object reference. CP-14's historical vulnerability remains reproducible only in unchanged CP-14, without rewriting its evidence.

## Interpretation and limitations

These are bounded in-process Python tests, not exhaustive assurance or real-world measured false-accept rates. This implementation is not a sandbox: hostile code with direct `vars()`/private-field access, unrestricted `__new__`, monkey-patching or custom serializers could bypass object-level safeguards. No remote source read, production administrator authentication, durable state, cross-process reservation or deployment was tested. No existing CFC/HAWM or CASE 001/RIDI historical results were modified.

## Stop decision

Stop at CP-15 local candidate. Next action is an independent audit of the CP-15 construction/serialization boundary; do not start CP-16 or integrate into frozen baseline automatically.