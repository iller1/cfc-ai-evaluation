# PRR-03 — M24R1 recovery inspection, 4 December 2026

Follow-up to [PRR16 inspection](PRODUCT_PRR16_RECOVERY_INSPECTION_2026-12-04.md). **Offline source inspection PASS; executable integration NOT ESTABLISHED.**

## Verified artifact

CFC_HAWM_REDTEAM_SAFE_M24R1.zip, 14446 bytes, SHA-256 `c4aa3118793b68219d766f0d42e6d9e81a806666fda6384221f2905dd8428203`. CRC PASS, 7 entries, 0 duplicate names; normalized Windows separators for comparison. Five source hashes match SHA256SUMS.txt (manifest SHA-256 `ce3e9865e273da955015c250ef7aee6dc43ea1c577b421e23011f6e36153ab9b`); Python AST parsing 5/5 PASS. No imported or executed candidate modules.

Backend SHA-256 `eddb8ca0b88d5ca76257b5bdc534f5c0ffafD799c56d375e1f6e18d1045d7767` (case-insensitive) and guard SHA-256 `55759fbb26e8bf17c582ca557fb438d3311a6652bfb5bb52b3c189ea43422cf8` match the historical 281BR report identifiers. REVIEW_SCOPE.txt explicitly excludes wheel, runtime, state, ledger and local evidence; no static UI or complete startup package supplied. Bridge source pins frozen engine, wheel, runner and schema. No claim that those dependencies are present or verified at runtime.

## Static compatibility and limits

- M24R1 serves native /api/state, /api/chat, /api/state/manual, /api/handoff/{prepare,confirm,reject,run}, /api/cfc/status and /api/export. POST processing uses a process-local RLock. State and ledger are separately written. Two direct CFC POST routes return 403 in code.
- Mapping guard checks a fixed synthetic grammar, source row identity and polarity/validity, denies independence authority other than NONE, and is called at confirmation and before the CFC run. It does not check overall conclusion/evidence consistency (historical M21–M23 gap) or arbitrary real document semantics.
- PRR16 workspace uses a different facade: /api/native/{state,chat,manual,prepare,confirm,run,...} plus document-intake and document-review endpoints. Its portable server only allows document parse/AI-review POST and reports native disconnected. M24R1 is not a drop-in server replacement. Need the actual reviewer facade/owner runtime and compatible contracts; simply forwarding names is not enough.
- Legacy projection ALLOW is not execution authority; no promotion or permission to run a native service.

## Recovered later integration context

Previously supplied INT01_SYNTHETIC_RC2_R1_CANDIDATE(1).zip was read locally in the recovery environment. Archive SHA-256 `eef6f2fea95fb261b3da1f30db0d83b819aa1f4fb70821d048d1f67b23bfa851`. Embedded PRR16 ZIP hash matches the recovered exact PRR16 bytes (12ecba71062f9280d47ccfc32f956cba133f9d7e5b8643ac5e1440af14c1e422). README dated 26 November and OPEN_GAPS.md establish synthetic isolated integration candidate, RC1 NO-GO, RC2 not accepted, native runtime not connected. This is not complete integration or new replay. Existing INT02 G4F/G4H kit listings contain probes/staging scripts, not a demonstrated native product runtime.

INT01 pins three external native source identities, not bundled in RC2-R1:
- owner app.py: `0baa751d937159f3a8f4fe353d8b82195abc661b3ef0d5582a085fef6bb684d2`
- reviewer_server.py: `bfa8aed665f33a4b18c05bbb67b207e987b302c7c398623edc604aa4de95286b`
- live_effect_gate.py: `50b06dff29f99cb6e235657fc99f657290fd1739fafdb184605791653c2f7fe4`

## Next gate — PRR-04 (proposed)

Read-only locate exact pinned native sources in retained Windows folders, including the 280S unified candidate and later copies. Record hash matches and locations privately. If absent, inspect later runtime inventory or original ZIPs; do not substitute a similar filename or downgrade to an old UI. Once identities are found, inspect actual gateway/owner contracts and determine the smallest bounded reviewer integration path. No execution, no modification or release approval.

CFC/Wrapper/P74 FROZEN; M6 HOLD; E2E 0/6 closed; CP15 NOT CONNECTED; real authorization NO; Reviewer Release HOLD. Historical tests and negative findings preserved. This checkpoint publishes documentary findings and identities only.
