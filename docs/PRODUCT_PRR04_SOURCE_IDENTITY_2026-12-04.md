# PRR-04 — integration source identity recovery (2026-12-04)

Status: **SOURCE_IDENTITY_MATCH_3_OF_3 (operator-reported local hashes)**. Product integration and Reviewer Release remain HOLD; M6/live effect HOLD; CFC Anchor 0.2.90rc1 FROZEN.

## Recovered source identities

Paths below are relative to the operator's Downloads directory; no private source bytes or user-specific absolute paths are published.

| Role | Relative path | SHA-256 |
| --- | --- | --- |
| Reviewer gateway M37 | EVIDENCE_COPILOT_M37_OLLAMA_NATIVE/reviewer_server.py | bfa8aed665f33a4b18c05bbb67b207e987b302c7c398623edc604aa4de95286b |
| Native HAWM owner | CFC_HAWM_PRODUCT_v0_9_WINDOWS/CFC_HAWM_PRODUCT_v0_9/_local_hawm/app.py | 0baa751d937159f3a8f4fe353d8b82195abc661b3ef0d5582a085fef6bb684d2 |
| Legacy live-effect gate (reference only, not execution authority) | CFC_HAWM_UNIFIED_CANDIDATE_280S/live_effect_gate.py | 50b06dff29f99cb6e235657fc99f657290fd1739fafdb184605791653c2f7fe4 |

Reference values recovered from historical INT01 E1 R1/R2 diagnostics and INT02 N9/N10/N11 static inventories. Operator supplied PowerShell Get-FileHash output on 2026-12-04; comparison of full digests matched. This is not independent verification of local bytes.

Earlier 280S reviewer_server.py (940dbdd68fce47966ecde6557a10c73978fafed7d6cf4effd67f49d265b305d9) and isolated HAWM app.py (cbcdf3e49f482efbb0a99819b733677b3e2f64cf2132e25050ab535efe436374) matched older STEP 183 records, not the selected gateway/owner references. Preserve both without substitution.

## Scope and next gate

PRR16 UI and M24R1 recovery are documented in preceding checkpoints. No inference that these variants are already compatible or that M24R1 is the selected native owner. PRR-05: read-only inventory of M37 gateway dependency files against INT02 N10/N11 pins; subsequently inspect contracts and frozen engine identity before selecting a disposable integration candidate. No runtime start, state read, source modification, effect execution, publication of private code, authorization, promotion or merge in this checkpoint.

Product objective: reproducible Reviewer Release for independent review, then presentation to 100 companies and market feedback. Preserve existing research boundaries.
