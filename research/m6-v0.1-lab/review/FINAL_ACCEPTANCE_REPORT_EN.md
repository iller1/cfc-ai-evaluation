> PUBLIC COPY OF PRIVATE REVIEW. Paths named inputs/ or review/verify_evidence.py below refer to the original restricted audit packet. Raw legacy consoles and operator transcript are deliberately not included in this public derivative. See PUBLIC_PROVENANCE.json. The original private report remains unchanged.

# CFC M6 — Step 10 technical acceptance review
**Date:** 2026-12-24 (Europe/London)  
**Review type:** AI-assisted developer/self-review; not independent assurance.  
**Object:** M6_SECURE_INTEGRATION_v0.1_CANDIDATE.zip, SHA-256:
`b4a2c6dc7efbcf85cdbe0d4c3f7707cbd45f7db02fa32cf11bae63f4801b937e`.

## 1. Decision
**ACCEPT_WITH_CONDITIONS — synthetic laboratory candidate only.**  
**GO_FOR_FROZEN_AUDIT_SNAPSHOT.**  
**NO_GO_FOR_PRODUCTION_OR_RUNTIME_PROMOTION.**  
**NO_PUBLICATION_PENDING_OWNER_ACCEPTANCE.**

Step 9.5 operator-executed Windows tests meet the predefined numerical acceptance target (22 native + 44 legacy). Step 10 confirms consistent evidence and the new API's bounded design. It does not establish that the package as a whole is an exclusive or independently secured execution boundary. The frozen review snapshot is an unchanged candidate plus evidence and review artifacts, not a new controller version. The candidate remains NOT_PROMOTED. Unknowns and limitations must travel with every external claim. No repository action, publication, or external transfer was performed.

## 2. Chain of custody and evidence
Seven inputs (one candidate ZIP and six operator-submitted Windows artifacts) are copied byte-for-byte into inputs/. The outer candidate hash matches the prior release receipt and operator transcript. Candidate ZIP has 39 entries, 38 manifest payloads; all match, unique safe paths and no CRC failure. Nested original ZIP SHA-256 cfd26946b89254602fedc1b7cd8544831308627352551091b18518e35a5d57a4; 17 entries, 16 manifest payloads; all 17 original entries byte-identical to baseline/. No CFC Anchor is included; no Anchor modification was performed. No claim about external repository identity is made.
The evidence verification script recomputes hashes, checks ordered case identities and independently authored expected outcomes against inspected test code, checks actual/expected counts and termination sequences, parses three legacy console JSON blocks and one atomic JSON block, cross-checks these against the pasted transcript, and compares every native console row against the native JSON. All checks passed. Native exit, legacy exit, atomic exit = 0, status REVIEW_REQUIRED_NOT_PROMOTED. See review/EVIDENCE_VERIFICATION.json.
The Windows artifacts are operator-provided, not cryptographically attested by an independent recorder. The five separate legacy result JSON files were not submitted; their contents are corroborated by console records (AC tabular, bridge/IR/recovery/atomic structured console JSON). Do not describe console and pasted transcript as independent repetitions. The hash manifest establishes integrity of the received evidence, not truth of the execution or signer identity. The original transcript and console contain local username/path information; share privately with authorized auditors only, or prepare a separately labeled redacted public derivative.

## 3. Results
| Suite | Received / reconciled | Scope |
|---|---:|---|
| Native E2E | 8/8 | C# via direct PowerShell child process |
| Native regression | 8/8 | Current integration |
| Native recovery | 6/6 | Eight terminated child processes |
| Legacy AC | 10/10 | C# v0.3 historical-clock fixed fixtures |
| Legacy bridge | 10/10 | Report handoff, synthetic qualification |
| Legacy IR | 8/8 | Old registry/restart |
| Legacy recovery | 6/6 | Eight terminated child processes |
| Legacy Atomic | 10/10 | Harness eligibility, exception interrupts |
| Total | 66/66 | Counts of cases, not a production-reliability percentage |

Windows report: Windows 11 build 26300, Python 3.14.7 x64, SQLite 3.50.4, cryptography 51.0.1 per console, report UTC 2026-12-24T14:41:05.065008+00:00. First attempt was blocked by missing cryptography; subsequently installed and rerun in same extracted candidate, manifest verified. No test failure in that aborted preflight. Native E2E01 positive yielded exactly one effect. E2E02–07 each denied with zero effects. E2E08 committed then duplicate, one effect. All RC boundaries/counts match; no hardware-power-loss claim.
Reviewer execution in this turn: unchanged reference suite 22/22 PASS on Linux, five targeted probes (see review/BOUNDARY_PROBES.json). Actual native Gate unavailable on Linux returned DENY/ERROR/zero effects. No C# rerun by reviewer; Linux Python RSA reference is diagnostic, not C# equivalence.

## 4. Source and trust boundary
Reviewed all relevant execution and test paths: secure_gate.py; VERIFY_LIVE.ps1; test_candidate.py; RUN_WINDOWS.ps1; verify_manifest.py; baseline M6AuthorizationCore_v0.3.cs, TestBridge.cs, atomic_lab.py, bridge_lab.py, intent_lab.py, recovery_lab.py and RUN_* scripts. The approval controller v0.2 is historical, not invoked by live bridge. The v0.3 exact source and TestBridge hashes are checked in VERIFY_LIVE.ps1:6–7. C# verifies exact bytes, policy bindings, signer pin, RSA signature, status/time (C# lines 85–255), returns eligibility only. Python holds BEGIN IMMEDIATE during approval read and verifier call; verifies exact request/payload hashes, intent, nonce, approval binding and revocation; checks current time again; writes a single synthetic effect with UNIQUE intent, nonce and approval (secure_gate.py:60–80). No caller-provided eligibility string, report path, or clock enters Gate.commit. PowerShell receives wire JSON via stdin, not a diagnostic decision report; return code 0 is accepted only for the locally invoked verifier without stdout/stderr (secure_gate.py:49–59; VERIFY_LIVE.ps1:9–24). Failure or unavailability denies: tested on true Gate locally for missing runtime; native harness treats ERROR separately.

**Trust assumptions:** Gate construction, configuration, approved database and schema, code, Python/PowerShell runtime, SystemRoot environment, filesystem, OS clock and process are trusted administrator-controlled. Hashes in provided config are integrity pins only if config itself is trustworthy; they do not independently establish a trust root. No OS service boundary or separate untrusted client process/API is implemented. The database owner can modify rows; no claim against malicious same-process code, root/admin, replacement or rollback of DB, clock manipulation, transport attacks or distributed revocation. SQLite write lock linearizes revocation in the same database; E2E07 demonstrates pre-execution revocation after prior verification, not every timing interleaving. Expiry is rechecked before COMMIT, not atomically with its physical completion. Effects are synthetic rows, not financial, external, or irreversible real-world operations.

## 5. Findings and conditions
| ID | Classification | Evidence / condition |
|---|---|---|
| F01 | Promotion blocker (conditional lab permitted) | Legacy atomic API remains directly callable with a text eligibility result and caller clock. Probe P01 committed one effect on isolated legacy schema without RSA. Probe P02 against fresh secure schema raised OperationalError (no payload column), zero effects. No demonstrated bypass into unchanged secure DB via this legacy function; package-wide exclusivity is NOT established. Keep baseline/test harness out of deployable runtime, enforce separation and retest before any operational release. Preserving the original in a nested audit ZIP is allowed. |
| F02 | Promotion blocker | Trust config/self-supplied pins, DB path and approval provisioning are admin assumptions, not authenticated deployment boundary (secure_gate.py:32–48). Runtime script/system environment trusted; source hashes do not authenticate entire environment. Demonstrate least privilege, provisioned trust root and protected DB/code/clock before an operational claim. |
| F03 | Semantic issue, no extra effect observed | Duplicate query uses OR over intent, nonce, approval (secure_gate.py:75), not exact request identity. P04 reference probe: two distinct valid signed/provisioned intents with same nonce gave COMMITTED, DUPLICATE; only I1 stored. DUPLICATE must mean uniqueness conflict/no new effect, not proof that this request completed. Before promotion distinguish exact replay versus conflict, verify native case. No candidate source change made. |
| F04 | Coverage limitation | E2E03 writes a simplified fake report into temporary DB directory and supplies forged signature (test_candidate.py:109–112). It confirms rejection in that scenario but does not independently isolate report influence; actual Gate has no report reader by inspection. P05 reference diagnostic tests invalid then valid signature with report present; DENY then COMMITTED. Native isolated comparison and correctly formatted report/path perturbation remain not run. |
| F05 | Coverage limitation | E2E04 and E2E05 reject altered caller parameters before C# verification; REG08 fails approval-ID mismatch before DB; no distinct native case for tampered approval hash with same intent/approval, or wrong trust config with independently held pins. AC fixtures add credential/parser checks but not all integration mutations. Do not claim broader coverage from 66/66. |
| F06 | Scope limitation | Recovery uses real process termination at instrumented before/after SQLite COMMIT; no power loss, external side-effect atomicity, cross-DB rollback or distributed ordering. E2E07 and RC04/05 cover prior verification/expiry/revocation, not live concurrent revocation or expiry exactly at commit. |
| F07 | Packaging/evidence condition | Candidate verify_manifest.py checks listed entries but not unexpected extra files; this review performed exact ZIP inventory check. The manifest is not signed, and runtime script is not separately pinned on each call. Audit archive manifest is attached; source candidate README is time-of-build historical and still says native not run. This review supersedes that status only for operator run. |
| F08 | Evidence limitation | Raw legacy JSON files and independent native reproduction unavailable. Console counts reconciled; preserve originals, request raw files and environment/tool identities at external audit if required. No independent audit claim. |

## 6. Acceptance matrix
- Source identity/integrity: PASS (within received artifacts).
- Windows acceptance numerical criteria: PASS (operator-submitted, reconciled).
- Native bounded direct verification design: PASS WITH CONDITIONS (trusted local environment).
- No legacy bypass into untouched secure DB: one narrow probe PASS; package-level separation NOT ESTABLISHED.
- Generic duplicate exact-replay semantics: unresolved / no extra observed effect, promotion blocked.
- Evidence custody and audit snapshot: PASS, explicit limitations.
- Operational readiness: NOT PROMOTED.
- Independent review: NOT RUN.

## 7. Handoff
Use this packet as a frozen evidence snapshot for an independent reviewer. Ask them to reproduce Windows native 22 and legacy 44, independently inspect trusted configuration/approval lifecycle, test legacy separation and exact replay collisions, and record independent conclusions. Do not suppress FAIL or unresolved outcomes. Do not deploy, call a real transaction, or publish without owner approval. Source patch or expansion is deliberately outside this step; any new version must carry a new manifest and replay evidence.
