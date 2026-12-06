# PRR-08F — composer UI candidate build (2026-12-04)

Status: **COMPOSER_BUILD_COMPLETE / BROWSER_OBSERVATION_PENDING** (operator-reported).

User requested the shared document attachment control beside the chat composer, rather than a separate upper panel. PRR11 supplied a layout reference; retain PRR16 logic and PRR08C backend. New candidate PRR08_REVIEWER_SOURCE_CANDIDATE_v0_2_COMPOSER, separate from v0.1.

Patch ZIP SHA-256: 3792831d704fee49886d63001538b8f96204c7927348349a4ce5efd9e72760ce. Browser harness browser_composer.py SHA-256: eb6ed8d0d35b9f4a2a9bcb16802598c9aa931ec429660c32f7861093f921ff70.
New workspace.html SHA-256: 4a681263f3871b68c37de4537c499fe98eb161cb5dd84dba7601720bdc2c0f2f.
New workspace.css SHA-256: 5173579b80635d8556f311c62fa16d80be9af76b7d1dae4d78ba392b19cb27a8.
Unchanged workspace.js SHA-256: d2b77fb6d289d7c805082c2e6ba320f41e1a969c1508a568b97be5e45d27856f.

Operator reports parent identities PASS 17/17, candidate identities PASS 17/17, JS and Python byte identical 15/15, no runtime started. Existing directory guard prevented overwrite during first attempts. Historical 53/53 local checks belong to prior candidate; not a new regression run.

Next: restricted browser_composer.py observation against pinned v0.2, synthetic document and mocked provider only. Verify visible placement, import, document response, removal, general chat, mode switching where available. Known inherited ephemeral general-history reset and stale import-feedback race not corrected by HTML/CSS patch; do not claim history preservation. Native HAWM disconnected, no real CFC or model, no document binding, no release promotion. CFC FROZEN; M6 HOLD; CP15 NOT_CONNECTED; Reviewer Release HOLD. Documentation-only, draft PR #119.
