# PRR-02 — PRR16 recovery inspection, 4 December 2026

Follow-up to [recovery inventory](PRODUCT_RECOVERY_INVENTORY_2026-12-04.md). **Offline artifact inspection PASS; runtime acceptance NOT ESTABLISHED.** PRR-02 is the new recovery gate, not a historical PRR repair version.

## Artifact identity and actual checks

Received archive: EVIDENCE_COPILOT_PRR16_SINGLE_DOCUMENT_BUTTON_CANDIDATE(1).zip (duplicate filename suffix, not a version identifier).
- Size: 231797 bytes.
- SHA-256: `12ecba71062f9280d47ccfc32f956cba133f9d7e5b8643ac5e1440af14c1e422`.
- PRR16_MANIFEST.json SHA-256: `b4d62558576e14536f04da41ab49dbbd742c283caa4b00a8e5213fe7d7e68036`.
- ZIP CRC PASS; 99 entries; unique names; exact manifest membership (97 listed files plus manifest and verifier); 97/97 hashes match.
- Embedded PRR15 manifest comparison: changed listed paths workspace.html, workspace.css, workspace.js, test_prr15_visible_entry.js. Other inherited listed hashes match. This compares embedded manifests, not the original parent ZIP. Recorded parent archive SHA-256: `afe18f880303c2d60af09c441fd374534ad9b63243a0b6ca9b6896178ce2ac09`; parent bytes not independently inspected in this step.
- workspace.js SHA-256: `d2b77fb6d289d7c805082c2e6ba320f41e1a969c1508a568b97be5e45d27856f`.
- portable_server.py SHA-256: `9b7af8d70553c607570cacdf7a7178c1ffdcb318558c3b3c547fd87799941860`.

## Recovered implementation and historical tests

PRR16_README.md and PRR16_LOCAL_TEST_RECEIPT.json (24 November) specify a single visible document-upload action in both modes, canonical input, automatic parsing, mode preservation, generation-protected import feedback, removal without historical HAWM deletion, and EN/PL. Legacy controls remain hidden for compatibility; the PRR15 two-entry UI test contract is explicitly superseded.

The enclosed historical receipt reports Python 136 executions (135 pass, 1 skip, 0 failures; not independent cases), targeted Node tests and four rejected mutants, inherited JS suites, and headless Chromium with controlled fetch stubs/actual parser responses. Browser-to-HTTP navigation was blocked; no live HTTP Chromium race or native HAWM end-to-end acceptance was claimed. No fresh functional tests were executed during recovery. Later operator evidence was not recovered in this step.

## Actual integration boundary — static source inspection

portable_server.py listens on port 8780. GET /api/native/status returns HTTP 503 with native_hawm_available=false, native_hawm_runtime_verified=false, reason=P71_NATIVE_HAWM_DISCONNECTED, passport_cp15=NOT_CONNECTED. POST allowlist contains only /api/document-intake/parse and /api/document-intake/ai-review; other POST paths return 403. No native HAWM or frozen CFC source is included. This UI provides a mode choice but does not establish functioning native HAWM integration. Do not confuse PRR16 with a complete Reviewer Release.

## Next recovery gate — PRR-03 (proposed)

First recover prior PRR16 Windows/browser acceptance receipts, if available, before repeating tests. Inspect the retained unified candidate 280S and the subsequent M24R1 safe red-team candidate to identify a possible native integration counterpart, exact API contracts, dependencies and recorded acceptance. Review the relevant INT02 runtime checkpoint if needed. Do not connect services, execute code, modify frozen artifacts or create new production patches during recovery. If no later acceptance exists, define a narrowly scoped operator validation for the selected exact candidate.

PRR16 CANDIDATE_NOT_PROMOTED / FREEZE HOLD. Native HAWM end-to-end NOT DONE in historical receipt; external review NOT DONE; exact historic PRR5 attack bytes UNRESOLVED. CFC / Wrapper / P74 frozen; M6 HOLD; E2E 0/6 closed; CP15 NOT CONNECTED; real authorization NO; operational NO GO; Reviewer Release HOLD. Only identities and documentary findings published, no private ZIP contents.
