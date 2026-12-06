# PRR-07F — integration source review and candidate decision (2026-12-04)

Status: **REPORT_HASH_MATCH / EMBEDDED_SOURCE_DIGESTS_MATCH_5_OF_5 / STATIC_REVIEW_COMPLETE_FOR_SUPPLIED_SCOPE**.

Operator report PRR07F_INTEGRATION_REPORT_20261204_141049.txt SHA-256: 5919e61d22e47db223876ed4fc7145a9150d5c7cffedba290e9cca2c6ed2422a. Received report bytes independently hashed in review environment and matched operator digest. Reversed report newline translation and removed report separators to recover all five embedded source byte sequences; their SHA-256 digests match the stated source pins. This verifies received bytes, not independent custody of the operator machine.

Findings:
- PRR16 and M37 intake cache record fields, lock, TTL (3600 seconds) and capacity (3) correspond statically. PRR16 bridge validates source/extracted digests and expiry, imports quote_verifier.check_quotes and returns the newer context/quote/conflict fields. Provider coverage remains explicitly unverified; quote checking is not semantic entailment.
- PRR16 intake adds encoding-aware XML DTD/entity refusal, namespace-aware tracked-change refusal and explicit hidden-text refusal compared with M37's byte-string checks. Do not regress to M37 extraction.
- M37 bind_excerpt is a separate explicit provenance-only journal operation. It checks excerpt membership, exact captured HAWM article, expected digest and two state reads; a state change after the last read and before append is not ruled out. Do not treat it as atomic binding, source authentication, evidence admission or publication authorization.
- Guarded 281BR owner has compatible-looking core prepare/confirm/run paths and response shapes, calls mapping guard at confirm and pre-run, and explicitly refuses two direct CFC POST routes. Native POST serialization is process-local; state and ledger are separate writes, GET load_state can initialize local data. Mapping Guard checks selected rows against exact synthetic grammar and refuses VERIFIED independence. It does not establish complete source coverage, conclusion correctness, arbitrary document semantics, or universal authorization. Gateway bypass/route reachability remains to be reviewed.

Decision: stage a separate non-runnable document-component candidate, preserving PRR16 extraction and AI bridge plus exact archived quote_verifier; add the M37 bind_excerpt function in a copy with lazy imports of native journal dependencies. No changes to original sources. Static compile and source/manifest checks only; subsequent synthetic contract tests required. Verify M37 digest helper and gateway contracts before enabling binding; keep document binding unavailable until its integration boundary is evaluated. Do not copy historical state. No assumption that guarded owner can be promoted, or that CP15 is connected.

CFC FROZEN; M6/live effect HOLD; Reviewer Release HOLD; CP15 NOT_CONNECTED. No model call, project module import, runtime execution, effect authorization, merge or release.
