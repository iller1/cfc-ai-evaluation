# PRR-06B — selected frozen CFC package check (2026-12-04)

Status: **REQUIRED_FILES_PRESENT_7_OF_7 / MANIFEST_ENTRIES_MATCH_108_OF_108 / CONFIG_PINS_MATCH_2_OF_2**.

Operator-reported PowerShell transcript:
- Required files present: server.py, demo_config.json, custom_case_runner.py, verify_reviewer.py, verify_release.py, SHA256SUMS.txt, cfc_anchor-0.2.90rc1-py3-none-any.whl.
- REQUIRED_FILES: 7 / 7
- WHEEL_SHA256: b3b1f11e060289afa4e7da61072f2c31be7f0da1786be90682ec307d4e1f5303
- ENGINE_SHA256: 77a7547c02ce4aac3d3abc759bbd266f4251de9149da2308454527c7f2dea5c0
- MANIFEST_PASS: 108
- MANIFEST_FAIL: 0
- PRR-06B COMPLETE

Candidate path relative to Downloads: CFC_HAWM_PRODUCT_v0_9_WINDOWS/CFC_HAWM_PRODUCT_v0_9/_local_engine/CFC_DEMONSTRATOR_v1.0.

Scope: local manifest consistency and presence of selected required files; not independently authenticated manifest, exhaustive inventory, runtime validation, or integration evidence. PRR-06A separately established operator-reported matching wheel and extracted-engine digests. Next PRR-06C: read-only direct byte comparison of both wheel files, their embedded engine members and corresponding extracted engine files for reviewer and native HAWM paths. No project imports or execution. Then assess actual interface contracts and choose a disposable integration candidate.

M37 engine attachment remains missing. CFC FROZEN; M6/live effect HOLD; Reviewer Release HOLD. No code change, installation, copying, authorization, promotion or merge.
