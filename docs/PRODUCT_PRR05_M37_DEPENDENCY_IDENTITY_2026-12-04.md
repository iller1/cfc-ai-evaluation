# PRR-05 — M37 selected dependency identity (2026-12-04)

Status: **MATCH_7_OF_7**, based on operator-reported PowerShell comparison against INT02-N11 source pins. This is not independent verification of the local bytes or a complete dependency inventory.

| File (relative to EVIDENCE_COPILOT_M37_OLLAMA_NATIVE) | Expected SHA-256 | Reported result |
| --- | --- | --- |
| document_authority_intake.py | fcbbf67d6b3b921ba84c16c8860e451ee69e9d78123a4f2b9d78656c78d89ae1 | PASS |
| document_claim_bridge.py | a9a5773494b7bb4fbc0aabd542f115f81f80a5c7f7e0bfabf3af18acbe444c7f | PASS |
| document_intake.py | f12bca77d016044ff2439963814925eea0c92e81b725015dfe340b1ed25c8bab | PASS |
| document_review.py | d1a85ef92798d6f76fb01f7528eece143c64481054768b1631d91c16de937db9 | PASS |
| issue_lineage.py | 24213d2a6f928f969bc7b2f43400aec3c7e22ae3a8635a36e7785caf3e40ad54 | PASS |
| product_proposals.py | 104b28b2b913cd32c685086b05907ca3d199fddc22130125710cbc5432b56fcf | PASS |
| reviewer_server.py | bfa8aed665f33a4b18c05bbb67b207e987b302c7c398623edc604aa4de95286b | PASS |

Operator output: PRR-05 MATCH: 7 / 7; PRR-05 COMPLETE. PRR-04 source identities remain recorded separately.

Next: PRR-06 read-only attachment inventory of the frozen engine and remaining known M37 pins (document_ai_bridge.py and local live_effect_gate.py). Determine whether the exact release wheel and/or extracted engine are available; configuration alone is not proof of actual engine bytes. Then assess the product integration contract without assuming PRR16, M24R1 and M37 are interchangeable.

No runtime execution, state access, source modification, authorization, real effect, merge or promotion. CFC FROZEN; M6/live effect HOLD; Reviewer Release HOLD.
