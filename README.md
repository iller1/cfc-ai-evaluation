# CFC — AI Evaluation & Control Framework

> **Quick navigation (updated 19 December 2026):** [Demonstrator](demonstrator/README.md) · [Frozen/project status](PROJECT_STATUS.md) · [Integration Layer](integration/README.md) · [Reference shelf: preserved older work](REFERENCE_INDEX.md) · [AI evaluation portfolio](https://github.com/iller1/ai-evaluation-portfolio)
>
> **Evidence boundary:** CFC Anchor and Operator Wrapper remain frozen. Experimental integrations are not production authorization systems. Archived materials stay at their existing paths; none were deleted or moved.


CFC is an experimental framework focused on one narrow reliability question:

> Does the available evidence and current system state actually justify a definitive conclusion?

It is not presented as a general AI-safety system, a production-ready enterprise control layer, or a replacement for model evaluation, factuality testing, or domain review.

## Start here — prospective clients and independent testers

- **For organisations:** if AI-assisted QA, supplier review or a similar workflow can reach a conclusion before required evidence is available, CFC offers a bounded, explicit evidence-state check for evaluation. Discuss one synthetic workflow with the project author before considering a pilot. In the [author-led Windows checkpoint](checkpoints/CFC_ENTERPRISE_PILOT_RC6_WINDOWS_ACCEPTANCE_2026-12-18.md), four synthetic chair-quality records matched their expected decisions (4/4); this is not evidence of actual manufacturing outcomes or business effectiveness.
- **For independent Python developers:** see the [RC6 tester invitation](integration/TESTER_INVITATION.md) and [current candidate instructions](integration/README.md). The 15/30-minute targets remain unverified. Contact the project author to register interest in a controlled, offline, synthetic, read-only/non-authorizing evaluation when distribution is authorized. RC6 is not publicly downloadable, and company distribution remains HOLD.

## Start here — three productization tracks

These are distinct experimental tracks built around the same frozen CFC foundation.

| Track | Current disposition | Where to start |
|---|---|---|
| **CFC Integration** | Enterprise Pilot RC6 frozen for bounded synthetic evaluation; author-led Windows technical gate passed, independent human first-use remains open. **Public RC6 binary publication is on HOLD.** | [RC6 status and instructions](integration/README.md) · [Windows acceptance checkpoint](checkpoints/CFC_ENTERPRISE_PILOT_RC6_WINDOWS_ACCEPTANCE_2026-12-18.md) |
| **CFC × HAWM — Document Chat** | Separate document-review prototype in development; current candidate is not approved for public distribution. The older reviewer package below is historical. | [Historical HAWM research and review materials](REFERENCE_INDEX.md#reference-shelf--cfc-x-hawm-experiments) |
| **CFC Industrial** | Planned configurable integration and simulated process demonstrator. No industrial release or operational control approval. | [Project status](PROJECT_STATUS.md) |

**For prospective testers:** the existing public Integration v0.4 RC1 and Enterprise Pilot RC2 are earlier candidates, not RC6. Do not use those packages as the current independent first-use test candidate. The standalone Demonstrator v1.0.1 fixes the original static-file exposure but does not include all subsequent RC6 input-validation and HTTP hardening. Do not run Demonstrator v1.0 or its historical RC1 browser server. No published package authorizes operational decisions or production use.

## CFC Minimal Commit Invariant — Technical Note v1.0

A short technical note formalising the minimal CFC state-transition rule is now published on Zenodo.

Core comparison:

`Δ_t := Diff(C_t, V_{t-1})`

Core commit invariant:

`¬A_t ⇒ ¬Commit(C_t)`

Minimal verified-state update:

`V_t = C_t` when `A_t = 1`; otherwise `V_t = V_{t-1}`.

Operationally, a generated candidate does not by itself authorize a change to verified state. If the required authorization condition is not established, the previous verified state is preserved.

- DOI: [10.5281/zenodo.22819553](https://doi.org/10.5281/zenodo.22819553)
- Zenodo record: [CFC Minimal Commit Invariant: A Technical Note on State Transition and Unsupported Closure](https://zenodo.org/records/22819553)

The logical implication itself is elementary and is not presented as a claim of mathematical novelty. The contribution of the note is its explicit role as a compact architectural state-control invariant within CFC.

## CFC Demonstrator v1.0.1

**Historical security maintenance release.** v1.0.1 supersedes the v1.0 browser server for its reported static-file issue. It is not the current RC6 pilot and does not include subsequent input-validation or HTTP-boundary hardening. Do not use v1.0 or RC1 browser servers; do not use v1.0.1 for current custom-input reliability evaluation. [Historical source and instructions](demonstrator/README.md).

The HTTP regression passed 38 checks on Linux. Release verification covered 109 manifest entries, 10 live replays, custom cases and reviewer A/B. The frozen Anchor is unchanged.

### Historical v1.0 release



- [Archived v1.0 record — do not run this browser server](https://github.com/iller1/cfc-ai-evaluation/releases/tag/cfc-demonstrator-v1.0)
- [Demonstrator source](demonstrator/)
- [Reconciliation status](demonstrator/RECONCILIATION_STATUS.md)
- [Historical RC1 release](https://github.com/iller1/cfc-ai-evaluation/releases/tag/cfc-demonstrator-v1.0-rc1)

The Demonstrator is an external layer over frozen CFC Anchor `0.2.90rc1`.

Operator Wrapper v1.23 remains byte-for-byte frozen and separate.

## CFC-next 0.3.0a2 — frozen decision-accounting baseline

A separately versioned CFC-next decision-accounting track has now been frozen
after the 0.3.0a1 process-isolation finding was repaired and re-tested.

Frozen ref:

`frozen/cfc-next-0.3.0a2`

Freeze merge commit:

`568282c1f66af9f1f2fad8cf2b04b08226b9aea6`

Validation at freeze:

- 14/14 positive decision-accounting fixtures PASS
- 12/12 negative controls fail-closed
- zero unexpected BOUND negative paths
- promotion-readiness all gates PASS
- 14/14 same-process state-isolation cases PASS
- deterministic full acceptance rerun PASS
- concurrent representative fresh-process positives PASS
- full repository CI: 32/32 workflows PASS
- frozen CFC Anchor 0.2.90rc1 unchanged
- no historical rescore

Candidate source SHA-256:

`dc8ae4f2d51296d68ecf5e75ac861faf1f50f062e1761e0814ce157f08a588a7`

See the [0.3.0a2 replication reference](replication/cfc-next-0.3.0a2/)
for the pinned manifest, validation commands, and claim boundaries.

This CFC-next baseline is separate from the historical frozen Anchor and from
the Demonstrator v1.0 release.

## Integration Layer — experimental productization track

A separate experimental integration layer is being developed over the frozen Anchor to reduce first-use friction without modifying controller behavior.

Current bounded evaluation candidate: **CFC Enterprise Pilot RC6 / Integration Layer 0.4.1rc4**. See the [frozen RC6 checkpoint](checkpoints/CFC_ENTERPRISE_PILOT_RC6_2026-12-18.md). RC6 is not currently a public binary release. The earlier v0.4 RC1 and RC2 Releases are preserved as historical artifacts.

The Integration Layer provides:

- installable Python integration package
- three-line Python API
- CLI / JSON input
- `cfc-doctor` integrity smoke check
- `cfc-demo` first-decision path
- bounded declarative mapping from explicit business fields to normalized evidence states
- access to the raw frozen-controller result for audit

This integration layer is **not part of the frozen CFC Anchor**. External usability remains unverified until unfamiliar developers complete the prepared timed tests.

See [integration/](integration/) for the RC status and claim boundary.

## CFC × HAWM — local reproducer and stale-state HTTP test (November 2026)

A bounded synthetic scenario was replayed through frozen CFC Anchor `0.2.90rc1` with an exact local raw-output match. A separate sequential HTTP test rejected a stale operator-confirmed mapping with status `409`. The operator prepared a private 23-file SHA-256 manifest and a draft independent-review protocol.

**Evidence class:** local, operator-reported; **not yet independently reproduced**. Executable/private materials are not included, and distribution terms remain unresolved. No claim of real-world authority, production readiness or downstream action authorization is made.

- [Read the public technical report and proposed independent review protocol](replication/cfc-hawm-281aa-local-replay/README.md)

## CFC × HAWM — Mapping Guard v0 (local synthetic API integration, November 2026)

An isolated guarded HAWM candidate rejected a deliberately mislabeled synthetic evidence record with HTTP `409`, accepted an aligned mapping, and then executed one confirmed handoff against the **unchanged frozen CFC Anchor**. Two identified direct CFC API routes returned HTTP `403`. The resulting claim was `SUPPORTED` but `control_closure=false` and the presentation remained `UNRESOLVED`.

**Evidence class:** operator-reported, same-host local tests; no independent reproduction. The guard checks an **exact synthetic text format** rather than arbitrary business-document semantics. The private source, ledger and runtime are not distributed; the reported difference between 49 mandatory gates and 50 raw gate fields remains not yet classified.

**Red-team follow-up (M21–M23):** A contradictory fixture (`conclusion=POSITIVE`, evidence `NEGATIVE / CURRENT`) passed HAWM confirmation and reached frozen CFC, which reported `QUARANTINED`, `control_closure=false`, and `UNRESOLVED` (9 false gate fields). This establishes a **candidate-conclusion/evidence alignment gap** in the bounded guard, **not** an observed unjustified CFC closure. A hash-checked operator-only before/after evidence copy was preserved locally; no independent reproduction or code release.


- [Read Mapping Guard v0 technical report, local outputs and non-claims](replication/cfc-hawm-281br-mapping-guard/README.md)

## HAWM + CFC Chat Prototype v0.4.2 — historical external reviewer package

A separate experimental HAWM + CFC chat prototype is available for a bounded independent replay. It is a state-aware conversation shell around an unchanged frozen CFC Anchor checkpoint.

The reviewer package includes the hardened prototype, setup/verification instructions, scope and non-claims, identity manifest, checksums, and a review result form.

- [Reviewer package page](HAWM_CFC_v0.4.2_EXTERNAL_REVIEWER_PACKAGE.zip)
- [Direct ZIP download](https://raw.githubusercontent.com/iller1/cfc-ai-evaluation/main/HAWM_CFC_v0.4.2_EXTERNAL_REVIEWER_PACKAGE.zip)

External reviewer package SHA-256:

`b6c5777cc95ed483ee2cd5e79476a550faeeca51be759fc91b94673150efb374`

Contained hardened prototype SHA-256:

`2ceb687004485c8aeef93150f80a0a6675185e403767a3163c1de51177d95a09`

This historical package was intended for a short independent replay of a bounded wrapper/integration checkpoint. It is not the current Document Chat candidate. It does **not** claim production readiness, arbitrary natural-language semantic mapping, real-world source independence, universal correctness, or independent validation until an outside reviewer actually performs and reports the replay.

## Validation boundary

Internal engineering evidence, controlled causal evidence, independent review, external replication, and product usability are separate evidence classes and must not be conflated.
