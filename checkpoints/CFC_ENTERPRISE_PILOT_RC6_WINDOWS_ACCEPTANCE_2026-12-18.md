# CFC Enterprise Pilot v1.0 RC6 — author-led Windows acceptance checkpoint

**Date:** 18 December 2026  
**Verdict:** PASS within the executed, bounded synthetic evaluation scope.  
**Evidence class:** Author-led execution with model-assisted guidance and review of the reported terminal/browser output. This is not independent human validation.

This record supplements the [candidate freeze checkpoint](./CFC_ENTERPRISE_PILOT_RC6_2026-12-18.md). No new release or change to frozen components is authorized by this record.

## Candidate and environment

- Archive: `CFC_ENTERPRISE_PILOT_v1.0_RC6.zip`
- SHA-256: `d89bf76b01ab0142aa91ee70b7037932436d1aed557227df07553756d67f33a5` — matched by Windows Get-FileHash before extraction.
- Windows 11 (platform reported by doctor: Windows-11-10.0.26300-SP0), PowerShell 5.1, Python 3.14.7.
- Fresh extraction; Integration Layer 0.4.1rc4; Demonstrator Pilot Patch 4.
- Doctor reported frozen wheel SHA-256 `b3b1f11e060289afa4e7da61072f2c31be7f0da1786be90682ec307d4e1f5303` and engine SHA-256 `77a7547c02ce4aac3d3abc759bbd266f4251de9149da2308454527c7f2dea5c0`, both identity checks PASS.

## Executed checks

| Check | Observed outcome |
|---|---|
| `python verify_bundle.py` | PASS — 171 distributed files |
| `python run_local.py doctor` | PASS — ALLOW and STOP probes; no venv or pip required for this route |
| `verify_v04.py` | 11/11 PASS (includes four supplier mappings) |
| `verify_rc3.py` | 30 PASS, checks complete |
| `verify_rc4.py` | 8 tests OK |
| `verify_rc5.py` | 7 tests OK |
| `verify_rc6.py` | 5 tests OK |
| `verify_integration.py` | 7/7 PASS |
| Integration suite total | 68 reported checks passed across the six suites; not a count of unique inputs |
| `verify_release.py` | PASS — 111 manifest files, 10/10 live preset replays, custom regression PASS, reviewer A/B PASS; matching Anchor and engine identity |
| `verify_http_boundary.py` | 36 passed, 1 skipped (outside-root symlink unavailable), 0 failed |
| `verify_rc4_http.py` | PASS — 11 rejected requests and one valid request |
| `verify_rc5_http.py` | PASS — 8 local Host/Origin/incomplete-body checks |

The conventional offline SDK installation in a Windows venv was not executed in this author session. The successful run_local route is not evidence of a conventional installation PASS.

## Actual browser interaction (author-operated, loopback)

- Server started at loopback; main UI and APIs loaded.
- Live A/B: identical synthetic supports, independence authority NONE → VERIFIED; SUPPORTED/STOP → VERIFIED/ALLOW as expected.
- Custom case: valid preset produced ALLOW; editing E1 validity removed the previous result and showed NOT RUN · CURRENT INPUTS; rerunning stale E1 produced UNRESOLVED/STOP.
- Guided path displayed CASE 01 → 03 → 09 → 10 → 07 with the expected STOP, STOP, STOP, STOP, ALLOW reference decisions. Navigation was observed separately from automated live preset replays.
- The favicon request returned 404. Ctrl+C ended the server with KeyboardInterrupt. Neither is a decision failure.
- The author explicitly found the technical interface confusing and information dense. The review required guidance; therefore it is not evidence of unassisted usability or the 15/30-minute targets. Record this as a usability finding, not a controller defect.

## Additional synthetic business scenario: chair quality review

A separate test policy and four input records were created outside the candidate package. The policy requires both frame and upholstery inspections; the frame check also requires the explicitly configured production line A. All expectations were stated before execution; every command completed with exit 0.

| Record | Expected | Observed | Explanation |
|---|---|---|---|
| Both inspections positive, line A | ALLOW | ALLOW | Both checks permit closure |
| Negative frame inspection | STOP | STOP | Frame check QUARANTINED; upholstery check ALLOW |
| Upholstery inspection absent | STOP | STOP | Upholstery check UNRESOLVED, engine NOT_EXECUTED for that check; frame check executed |
| Positive inspections, wrong line B | STOP | STOP | Frame scope_adequacy_valid failed despite VERIFIED claim state |

4/4 matched, zero unexpected ALLOW in these four executions. Input facts and policy semantics are operator declarations. The exercise neither inspects physical furniture nor validates actual manufacturing outcomes.

## Disposition and next gate

- Author-led Windows technical gate: **PASS within tested scope**.
- **GO:** proceed to independent human first-use testing on the identical, digest-pinned RC6 archive, restricted to synthetic, offline, read-only, non-authorizing evaluation.
- **HOLD:** public candidate binary publication and company outreach/distribution pending the separate distribution decision and acceptance gate; the present commit is metadata only.
- **NO-GO:** unattended deployment, real decisions, or operational authorization.

No new functional defect was observed in this session. Do not infer absence of all defects. The Windows symlink case was skipped; macOS, conventional Windows SDK installation, browser race/error combinations not exercised here, independent human usability, OS-level isolation, real-data effectiveness and comprehensive security remain open. No RC7 or controller modification is justified by the observed results. HAWM, Information Passport and M6/DCER remain outside this pilot. Preserve the candidate and document reproducible new findings before deciding whether changes are warranted.

The source terminal transcript and reviewer records are retained privately by the author; this public record is a concise results summary, not the raw evidence bundle. No private local paths or candidate binary are included.
