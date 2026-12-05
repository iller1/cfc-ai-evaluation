# PRR-08D — startup boundary review (2026-12-04)

Status: **REPORT_HASH_MATCH / RESTRICTED_HTTP_TEST_PROPOSED / UNRESTRICTED_STARTUP_NO_GO**.

Received PRR08D_STARTUP_REPORT_20261204_142829.txt SHA-256 verified locally in review environment: fd2000c1b002ab1469da989e3c1602f2ad3459e1ccd03f65f9e9b6092abc02c0. Operator reported manifest PASS 17/17; pypdf package metadata NOT_FOUND in isolated Python invocation. No project modules imported, server started, model called or CFC executed in PRR-08D.

Findings from supplied report:
- M37 gateway serves workspace HTML/JS/CSS from its root (L1198–1214); its standard main starts loopback HTTP and opens browser (L1419–1436).
- Native API uses a configured loopback port and ordinary urllib transport; port or reported runtime_verified does not prove upstream identity (L948–965, L1172–1178).
- M6 live effect returns 503 before old body (L1310–1313), but legacy attach, workflow save/evaluate, verify, case and custom routes remain reachable by other requests (L1343–1400). Do not expose them in the first smoke test.
- General chat transport defaults to ordinary urllib opener (L480–508); redirect/proxy handling requires real-provider boundary review. The document digest helper hashes UTF-8 exactly (L380). Journal append and HAWM state checks are not a shared transaction.
- PDF dependency remains unavailable in the tested environment; no installation performed.

Next PRR-08E: separate temporary copy of 17 pinned/recorded source files, restricted subclass of actual M37 handler, ephemeral loopback HTTP, synthetic provider transport, explicit native disconnection, deny-by-default route allowlist and traps for forbidden gateway calls. No standard main, no engine attachment, no native service, no document binding, no real provider calls. Test harness PRR08E_HTTP_SMOKE.py SHA-256 a97c62e19ba6a8aeb953acfc07cc418a78897a83d1306234cbfbb605349282bc; syntax checked only, operator execution pending. Four discovered module hashes are recorded observations, not independent provenance. Harness is a test boundary, not a production security sandbox or browser E2E test.

CFC FROZEN; M6 HOLD; CP15 NOT_CONNECTED; Reviewer Release HOLD. Documentation-only, no merge or promotion.
