# PRR14E-R8–R11 — controlled shutdown and restart persistence

Date: 2026-12-06. Business Application Roadmap v1.1 active.

Operator reported clean shutdown through the explicit test stdin stop mechanism: matching processes absent, active lock absent, original state, ledger and synthetic document SHA256 pins unchanged. Restart of same directory with --local-ai --hawm-ai --document-hawm-lab --test-stdin-stop succeeded. No migration or lock removal required.

R10 supplied browser text showed four historical messages, saved unresolved issue "Nie ustalono terminu dostawy. REF-739.", pending 0 and saved 1. It also showed an active attachment and prior action notices, contrary to expected fresh-view state. Browser origin/session identity was not established by the pasted text; therefore post-restart UI restoration remains provisional, attachment status UNRESOLVED. Next use a new private browser window at the current server URL, no attachment import, no chat or state mutations, inspect history and attachment separately.

R11 operator reported 17/17 named checks PASS: all four evidence pins, byte equality of live state/ledger/synthetic file to pre-shutdown copies, HTTP 200 from restarted server export, strict JSON canonical state and ledger equality to saved export, four chat messages, eight events, exact unresolved value, CONFIRMED and REJECTED terminal decisions, all stored proposal records including source bindings unchanged, zero recorded CFC runs, files unchanged during check. Strict parsing refused duplicate keys and nonfinite JSON constants. Evidence pins:
- state.json 47448675819f7a7d5935be6f14de6e0d8fba68ad16de03bf395803ce89e78310
- ledger.jsonl bed01f523937b280c536f260afe42fee3fd2363329dfb6d9f313738d4266a784
- PRR14E_SYNTHETIC.txt 4eaa456ec6586540578e7dd5ae6cdf7146ae6994398ed6e79a563c4fe5f8de2d
- native_export.json 3f06377adc5481a4ab216a595a5de35360d156a1da1c83861950bb2b64e5e208

Scoped controlled restart persistence PASS based on operator-reported execution, not independently acquired bytes. Does not establish crash recovery, atomic writes, durable source archive inside product, source authenticity, automated semantic verification, independent attestation or production readiness. No code changes. Next resolve fresh-browser attachment observation before moving to reliability testing in isolated disposable copies. CFC FROZEN; M6 HOLD; CP15 NOT_CONNECTED; Reviewer Release HOLD. No merge.
