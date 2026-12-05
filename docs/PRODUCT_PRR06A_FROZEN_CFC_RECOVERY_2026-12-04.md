# PRR-06A — frozen CFC artifact recovery (2026-12-04)

Status: **REFERENCE_ARTIFACTS_FOUND** (operator-reported SHA-256 inventory).

The operator's complete PowerShell transcript reports MATCHING_ARTIFACTS: 185 and PRR-06A COMPLETE. Parsing the transcript yields 79 matching wheel paths and 106 matching engine-source paths. These are copies, not independent tests or a complete inventory of all local files.

Reference wheel SHA-256: b3b1f11e060289afa4e7da61072f2c31be7f0da1786be90682ec307d4e1f5303.
Reference engine SHA-256: 77a7547c02ce4aac3d3abc759bbd266f4251de9149da2308454527c7f2dea5c0.

Selected attachment candidate for read-only inspection (relative to Downloads):
CFC_HAWM_PRODUCT_v0_9_WINDOWS/CFC_HAWM_PRODUCT_v0_9/_local_engine/CFC_DEMONSTRATOR_v1.0

The same Product v0.9 root contains the previously pinned native owner app.py, and matching vendor wheel, extracted vendor engine and frozen reference engine. Selection minimizes mixing variants; it does not establish compatibility or approve copying.

PRR-06 recorded missing _local_engine in M37. That attachment remains absent; PRR-06A resolves artifact availability only. Next: PRR-06B check candidate release manifest, wheel contents, config pins, required files and native vendor identity using read-only inspection. No execution of project modules.

No independent verification, runtime start, state access, source modification, installation, copy, authorization, real effect, promotion or merge. CFC FROZEN; M6/live effect HOLD; Reviewer Release HOLD.
