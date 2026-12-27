# CFC Enterprise Pilot v1.0 RC6 — candidate checkpoint

**Date:** 18 December 2026
**Status:** candidate frozen for bounded technical evaluation and independent human first-use testing. Not a public binary release, production admission or authorization to act.

> **Subsequent checkpoint (18 December 2026):** see the [author-led Windows technical acceptance](CFC_ENTERPRISE_PILOT_RC6_WINDOWS_ACCEPTANCE_2026-12-18.md) for the identical digest-pinned RC6 archive. The bounded Windows technical gate passed in that session; the original freeze-time statements below are retained as historical evidence. Conventional Windows SDK installation, independent human first-use, macOS, comprehensive security and operational effectiveness remain unverified. Public binary and company distribution remain HOLD.

## Artifact identity

| Item | Value |
|---|---|
| Candidate archive | `CFC_ENTERPRISE_PILOT_v1.0_RC6.zip` |
| Size | 956,802 bytes |
| SHA-256 | `d89bf76b01ab0142aa91ee70b7037932436d1aed557227df07553756d67f33a5` |
| Root manifest | 171 distributed files (172 including the root manifest) |
| Integration Layer | 0.4.1rc4 |
| Demonstrator | v1.0 Pilot Patch 4 |
| Anchor | 0.2.90rc1 (frozen) |

Frozen Anchor wheel SHA-256: `b3b1f11e060289afa4e7da61072f2c31be7f0da1786be90682ec307d4e1f5303`.

Engine SHA-256 reported by doctor: `77a7547c02ce4aac3d3abc759bbd266f4251de9149da2308454527c7f2dea5c0`.

RC6 adds a targeted structural mapping-policy guard: a proposed conclusion field cannot establish its own scope. The frozen Anchor and runner, normalized decision logic, Demonstrator and evaluation terms remain unchanged from RC5. Operator Wrapper v1.23 remains frozen and separate. HAWM, Information Passport and M6/DCER are not admitted by this checkpoint.

## Evidence at checkpoint

| Test scope | Recorded result |
|---|---|
| RC5 reviewer replay | 43/43 cases on each of two Linux execution routes; only the known scope-role collision changes from ALLOW to input rejection |
| Prior normalized result replay | 432/432 raw results and decisions preserved |
| Packaged regressions | PASS; Demonstrator 10/10 reference replays, HTTP boundary 38/38 |
| Separate model-assisted RC6 review | 111 distinct cases executed through two routes (222 executions); 160 input rejections, 46 STOP, 16 ALLOW; zero unexpected ALLOW relative to declared expectations |
| Evidence audit | 791 QA manifest entries and 223 recorded input/expectation entries verified; 111 output pairs byte-identical |
| First-use routes | Linux SDK and standard-library route passed in internal and one review environment; another review reported venv failure (symlink/ensurepip restrictions), with successful run_local fallback |
| Browser | Internal headless Chromium interaction passed tested flows; separate reviews could not verify actual browser interaction |

The review evidence is model-assisted, not independent human validation. A separate session without execution tools performed zero runtime tests and is classified NOT VERIFIED, not a defect or a runtime PASS. No claim of general correctness, third-party authentication, exhaustive security or business effectiveness follows.

## Release gate

- **GO:** author-led Windows technical check and independent first-use evaluation with synthetic inputs.
- **HOLD:** distribution to firms and public candidate binary publication pending the next acceptance gate.
- **NO-GO:** unattended deployment or operational decisions.

Windows, macOS, independent human first-use timings, operational effectiveness and comprehensive security remain unverified. The target timings are 15 minutes to the first decision and 30 minutes to the first own synthetic mapping; they are not achieved claims. A different field name does not prove independent evidence or correct business scope. ALLOW is a bounded closure result, not permission to act.

The exact candidate archive is retained separately in the author's project workspace. This GitHub record pins its identity and technical status; it does not contain the archive, release assets, review inputs or private logs. No new controller development is justified unless a concrete, reproducible defect within the current scope is established.
