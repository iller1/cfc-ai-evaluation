# PRR-06 — M37 additional pins and engine attachment inventory (2026-12-04)

Status: **PARTIAL / ENGINE_ATTACHMENT_MISSING_AT_M37**.

Operator-reported read-only PowerShell output:
- PASS: document_ai_bridge.py (expected SHA-256 8fe53c9c70338196b49fafc70bfd675ef0161d443e83f407762cb89aa3eb9cff)
- PASS: live_effect_gate.py (expected SHA-256 50b06dff29f99cb6e235657fc99f657290fd1739fafdb184605791653c2f7fe4)
- LOCAL_ENGINE_DIRECTORY_MISSING (EVIDENCE_COPILOT_M37_OLLAMA_NATIVE/_local_engine)
- PRR-06 COMPLETE

Together with PRR-05, 9/9 selected M37 source pins match according to operator output. This is not a complete dependency audit or independent verification.

No engine identity established in M37. Absence at the inspected location does not establish absence elsewhere.

Reference frozen CFC Anchor 0.2.90rc1 wheel SHA-256: b3b1f11e060289afa4e7da61072f2c31be7f0da1786be90682ec307d4e1f5303.
Reference engine SHA-256: 77a7547c02ce4aac3d3abc759bbd266f4251de9149da2308454527c7f2dea5c0.

Next gate PRR-06A: locate existing wheel or extracted engine in Downloads and compare exact hashes. Matching engine bytes alone do not establish release package identity, attachment completeness, or runtime compatibility. No reconstruction, installation, copying, execution, promotion, or merge yet.

CFC FROZEN; M6/live effect HOLD; Reviewer Release HOLD. Product first.
