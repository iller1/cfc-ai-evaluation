# CFC M6 — Secure integration v0.1 (laboratory research candidate)
**ACCEPT WITH CONDITIONS | NOT PROMOTED | Independent audit pending.**

This public-facing derivative preserves all executable candidate sources, tests and original baseline bytes unchanged. It is not the original private archive: one internal diagnostic path was redacted and the candidate manifest regenerated. The raw operator legacy console/transcript and original audit ZIP are withheld; public legacy JSON is derived from those consoles. See PUBLIC_PROVENANCE.json for hashes and transformations.

## Evidence observed
Operator-run Windows native C#–Python: 22/22 (8 E2E, 8 regression, 6 recovery); legacy: 44/44. Total 66/66 defined synthetic cases, not an assurance score. Original candidate manifest 38/38, original nested baseline 17/17 byte-identical. AI-assisted review repeated Linux reference diagnostic 22/22; no independently reproduced Windows run by reviewer.

## Scope and known findings
- Synthetic SQLite rows only; no real external execution, actual financial transaction, hardware power loss or production authority established.
- Trusted administrator owns config, pins, DB, code, OS clock and interpreter. No enforced external trust boundary, remote PKI or independent evidence custody claimed.
- Legacy API commits on its own schema; a probe against the new schema produced an error and zero effects; whole-package isolation is not established. **Never deploy or treat baseline/atomic_lab.py or ReferenceGate as an authorization runtime.**
- Two distinct signed intents with the same nonce gave COMMITTED/DUPLICATE in the diagnostic reference probe; only first intent stored. DUPLICATE is not proof this request completed.
- E2E report-independence test is limited; native isolated report contrast, approval hash mutation and exact replay/conflict investigation remain review work.
- No CFC Anchor modifications. No independent audit completed. Do not merge into an operational runtime, tag a production release or imply safety certification.

## Layout
- candidate/: public reproduction tree, historical lab code and evidence; see its historical README alongside this status update.
- windows_evidence/: original safe native report/console/status plus labeled console-derived legacy JSON.
- review/: technical acceptance report (public copy of private review), reconciled counts, diagnostic results and probes.
- PUBLIC_PROVENANCE.json: private source identities, unchanged candidate payload hashes and redaction mapping.
- SHA256SUMS.txt: public derivative manifest, excluding itself.

## Reproduce
Use a fresh extract of candidate/ on Windows, regular non-admin PowerShell 5.1, Python 3.14.7 x64 and cryptography 51.0.1 (same versions as operator run). From candidate/ run:
```powershell
python -B verify_manifest.py
powershell.exe -NoProfile -ExecutionPolicy Bypass -File ".\RUN_WINDOWS.ps1"
```
The runner creates a new output directory; record all result hashes and any failed/blocked results. For Linux diagnostic only: `python -B test_candidate.py --mode reference --report fresh_reference.json`. The historical candidate README's native NOT RUN status refers to its build time; the subsequently received Windows reports supersede that test status, not the candidate identity. Independent reviewers may request exact private artifacts through authorized channels. Do not disclose private raw evidence in public issue/PR comments.
