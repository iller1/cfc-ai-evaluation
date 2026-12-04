# PRR-06C — frozen engine identity (2026-12-04)

Status: **MATCH_7_OF_7**, operator-reported local read-only byte comparisons.

Reference wheel SHA-256: b3b1f11e060289afa4e7da61072f2c31be7f0da1786be90682ec307d4e1f5303.
Reference engine SHA-256: 77a7547c02ce4aac3d3abc759bbd266f4251de9149da2308454527c7f2dea5c0.

Selected Product v0.9 Windows root (relative to Downloads): CFC_HAWM_PRODUCT_v0_9_WINDOWS/CFC_HAWM_PRODUCT_v0_9.

Operator transcript:
- REVIEWER_WHEEL: PASS
- REVIEWER_EMBEDDED_ENGINE: PASS
- REVIEWER_EXTRACTED_ENGINE: PASS
- NATIVE_HAWM_WHEEL: PASS
- NATIVE_HAWM_EMBEDDED_ENGINE: PASS
- NATIVE_HAWM_EXTRACTED_ENGINE: PASS
- NATIVE_FROZEN_REFERENCE: PASS
- PRR-06C MATCH: 7 / 7
- PRR-06C COMPLETE

PRR-06B established local manifest consistency (108 entries) and required file presence (7/7). PRR-06C establishes reported reference-byte identity for the selected wheel and engine artifacts, not independent attestation, complete runtime identity, or compatibility. Recovery of frozen CFC artifacts is closed for this scope. M37 attachment remains absent.

Next: PRR-07 product interface contract inspection of exact PRR16 UI/portable server, M37 gateway, and native owner; identify necessary adapter and mapping-guard boundary without assuming interchangeability. Use existing INT01/INT02 findings rather than repeating research. No execution, state migration, source changes, installation, authorization, real effects, promotion or merge.

CFC FROZEN; M6/live effect HOLD; Reviewer Release HOLD. Product first.
