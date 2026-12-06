# PRR-08F — composer browser observations (2026-12-04)

Status: **COMBINED_HTTP_OBSERVATION_COVERAGE_7_OF_7 / LIMITED_UI_ACCEPTANCE**. Operator-reported local observations; not independent replication or full browser regression.

Candidate PRR08_REVIEWER_SOURCE_CANDIDATE_v0_2_COMPOSER. Browser harness SHA-256 eb6ed8d0d35b9f4a2a9bcb16802598c9aa931ec429660c32f7861093f921ff70. Sources PASS 17/17 in both successful observation sessions.

Initial attempt: 0/7, tracked URL query utm_source rejected by exact route allowlist. No product defect established. Retry using copied address succeeded.

Session A: 6/7, HTML/JS/CSS, native disconnected, document import (two HTTP 200 parse responses), document AI (one HTTP 200). Mock calls DOCUMENT only. Operator screenshot shows unified attachment button beside composer; reported document response Decyzja: WSTRZYMANO. with unverified source and no CFC evaluation labels. HAWM text field unavailable while native disconnected.

Session B: 5/7, HTML/JS/CSS, native disconnected, general chat (one HTTP 200). Mock calls GENERAL only. Operator reported Synthetic chat response. and no HAWM/CFC state change labels.

Both reports retain INCOMPLETE_OBSERVATIONS and MANUAL_EVIDENCE_REQUIRED. Union of observed categories is 7/7, not a single-session 7/7 pass. Both sessions report zero forbidden gateway calls, audit violations and unexpected successful routes, unchanged temporary and original source trees, server stopped.

Accept composer placement and observed synthetic document/general chat flows as working baseline for further integration only. Attachment-removal history preservation, stale feedback race, complete mode-switch lifecycle, real provider, native HAWM, mapping guard and CFC end-to-end remain unverified or open. Restricted harness not product security boundary. Prior 53/53 tests refer to v0.1. No merge or release promotion.

Next: stage pinned guarded native owner and identify dependencies without executing native server or frozen engine. CFC FROZEN; M6 HOLD; CP15 NOT_CONNECTED; Reviewer Release HOLD.
