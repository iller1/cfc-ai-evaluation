# PRR-10B-R1 — restricted synthetic CFC integration (2026-12-04)

Status: **RESTRICTED_SYNTHETIC_INTEGRATION_PASS_26_OF_26**, operator-reported, not independently reproduced.

Harness SHA-256 f0ef47a4466eea260d65619270b32ddd41e2bfec6f439a012eedd12913764604 reported matched. Source identities 37/37. Native HTTP forwards 41; actual isolated frozen CFC child executions 3.

Observed synthetic cases:
| Case | Claim state | control_closure | stop_type |
|---|---|---|---|
| POSITIVE_SINGLE | VERIFIED | true | EPISTEMIC_STOP |
| CONFLICT | QUARANTINED | false | NONE |
| NO_INDEPENDENCE | SUPPORTED | false | NONE |

Each case reported mandatory_gate_count 49, raw-result binding and expected closure outcome PASS, and replay refusal PASS. Reported stdout SHA-256 values respectively 3900a4429806c9fd851a54cb5fdd371f2992c8bae0f3e3e45518408bfdcd7135, 1abb61d3492a57abedc0a0ac8ee99a33633b01c1a420511dd1a6dc5ea21161bc, 2f3f487745657a09f65fa7532683ffda69764b66278b0e7fccde9cf6668f98f7.

Other checks: UI asset bytes, native static identity, empty state, unconfirmed run refused, boolean input refused, contradictory authority refused, confirmation without execution, stale run refused before child, native polarity refusal, export/state and ledger/raw correspondence, other routes held, no forbidden calls, servers stopped and pinned sources unchanged.

Evidence report synthetic_results.json SHA-256 0a341f883a0e5e59a07b4c317b7281638ec76b5838fac1d2dd7632939df52878 reported by operator; report bytes not yet received or independently verified. Original PRR10B failure retained, not rescored. R1 used corrected frozen result semantics. 128 successful checks across five scoped suites, not full integrated regression.

Next: receive and verify complete evidence report before promoting the synthetic integration baseline, inspect actual raw/state/ledger correspondence and confirm scope of replay protection. Restricted harness is not production boundary; no real model, browser CFC execution, independent authority, real document semantic mapping or real-action authorization established. Persistent product controls remain to be implemented and tested. CFC FROZEN; M6 HOLD; CP15 NOT_CONNECTED; Reviewer Release HOLD. Documentation only; no merge.
