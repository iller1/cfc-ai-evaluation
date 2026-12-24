# M6 secure integration candidate v0.1 — step 9.3
**Disposition: IMPLEMENTED CANDIDATE / NOT PROMOTED / native C# E2E NOT RUN.**
This is an AI-assisted research lab, not production authorization or independent assurance.

## What actually changed
The new execution entry is `secure_gate.Gate.commit(request, signature, payload, *, intent, nonce, approval)`.
No eligibility string, report filename, caller clock, or caller-selected verifier enters this interface.
The gate checks the exact signed request identity, nonce, approval ID and payload hash. It checks a distinct administrator-provisioned approval row bound to the exact request and payload hashes, current expiry and revocation state. It then invokes the unchanged C# v0.3 verifier synchronously via a fixed Windows PowerShell subprocess while holding the SQLite writer lock. The subprocess receives the signed bytes and local trust configuration over stdin, uses UTC from its own OS clock, and signals its result through process exit status (0 eligible, 10 denied, 11 error). The Python gate never reads an authorization report or accepts an external exit status. It uses a fresh subprocess call for every attempt, checks current expiry again, enforces UNIQUE intent, nonce and approval, and commits only a synthetic SQLite row.

The original 17-entry ZIP and extracted files are retained unchanged in evidence/original.zip and baseline/. The legacy scripts deliberately retain their former insecure experimental interface; **do not use baseline/atomic_lab.py or the test-only Python reference verifier as the new authorization gate.** No CFC Anchor file was changed or included.

## Trust boundary and limitations
* A local administrator provisions the trusted config (policy/certificate byte hashes) and the separate approval DB; neither is treated as untrusted caller request data. The trusted installer must protect the interpreter, script, sources, config, database, filesystem, runtime and OS clock from untrusted writers. The public Python class is not an OS sandbox and does not protect against arbitrary code execution inside its process, administrator compromise or SQLite file replacement. The trust config is not an independent PKI or remote authority.
* Revocation updates through the same SQLite database serialize with BEGIN IMMEDIATE. E2E07 checks a prior successful verification followed by revocation before execution. Revocation ordered after the transaction cannot retroactively undo it; no distributed revocation or real-time expiry/commit simultaneity is claimed.
* Clock is local UTC; no secure external time source or clock rollback detection. Time is checked within the transaction close to commit; there remains a finite check-to-commit interval.
* Only synthetic database effects. No external service, network transaction, hardware power loss, malicious filesystem actor, production access controls, or independent audit qualified. Duplicate response requires current authorization; after expiration/revocation the gate denies rather than grants new authority.
* Native PowerShell/C# path has been written but has NOT been executed or compiled in this Linux environment. No C# runtime or compiler was detected. The Windows run below is mandatory; diagnostic Python RSA verification does not establish C# equivalence. Native negative tests reject verifier infrastructure errors instead of counting them as authorization denials.
* Python reference test signer is ephemeral and private key remains in process memory; fresh synthetic certificates / requests generated at run time. No production credentials shipped. Test-only fixture generator and reference verifier are outside the execution API.
* Original AC fixtures use historical test clock; original regression replays are not live authorization proof. No GitHub publication.

## Tests and evidence
- Linux reference diagnostic: E2E01–08 8/8; REG01–08 8/8; RC01–06 6/6, including eight actual child terminations. Total 22/22. First attempt 21/22 due to a test function shadowing the concurrent module; retained in evidence. Subsequent run after diagnostic telemetry changes also 22/22.
- Linux native: BLOCKED_NO_WINDOWS_CSHARP, 0/8 E2E performed; explicit status file.
- Original legacy Python regression rerun: Atomic 10/10 (synthetic supplied eligibility), Bridge 10/10, Intent Registry 8/8, Recovery 6/6, total 34/34. Bridge/IR/Recovery consumed the previously saved Windows AC 10/10 report (SHA-256 13e35aeb9df7d729872e2079613278c8cf82bd7f437c9ba87e5a9e4b74c1246b), not a new C# run.
- Windows full rerun planned: native candidate 22 controls; unchanged legacy C# AC 10 + Bridge 10 + Intent 8 + Recovery 6 + Atomic 10 = 44 controls. Results are separate, not an assurance score. Native E2E 8/8 and all applicable regressions required before technical acceptance; independent review afterwards.

## Windows
Python 3.10+ with cryptography >=42 and Windows PowerShell 5.1. Use a regular non-admin PowerShell in a fresh extracted directory. If cryptography is missing, install in your chosen Python environment (e.g. `python -m pip install "cryptography>=42"`); the runner never installs anything itself. The execution-policy override applies only to each launched PowerShell process. No system policy changes.

Run: `powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\RUN_WINDOWS.ps1`

Send M6_NATIVE_E2E_RESULTS.json, M6_NATIVE_CONSOLE.txt, RUN_STATUS.json and the legacy M6_*_RESULTS.json files from the printed results directory. Even a failed or blocked report must be retained. Do not publish before acceptance.
