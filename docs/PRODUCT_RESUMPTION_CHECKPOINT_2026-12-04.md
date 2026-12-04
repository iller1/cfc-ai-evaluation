# CFC × HAWM — Product resumption checkpoint, 4 December 2026

Status: **PRODUCT RECOVERY / REVIEWER RELEASE HOLD**. This is a navigation and planning checkpoint, not a new test run or release approval.

## Product objective

Deliver a bounded, working, self-contained reviewer release that a previously unfamiliar reviewer can install, operate and assess without developer assistance. Present the product to 100 prospective companies, collect workflow-specific feedback and pilot interest, and let market evidence guide subsequent product direction. Preserve the accepted chat-first UX concept (shared document intake, separate human-reviewed and technical views). Avoid redesign or rerunning historical tests without a concrete reason.

## Recoverable checkpoints

| Date / checkpoint | Evidence and state | Recovery requirement |
|---|---|---|
| 28 Oct — private UI v0.4.9 | Existing local product copy; on 4 Dec operator reported 274/274 manifest matches and exact patched workspace.js SHA-256 `523ff2034c2a3b6c0c6cbd09d52862238e9fdaed8acd8a8bf171a3af3bb3d43a`; local startup reported original HAWM/CFC PASS and HTTP 200 UI/state. Restored history labelled historical; no current CFC result. | Preserve existing copy; verify shared import and backend compatibility only when necessary for target integration. No new UI version authorized. |
| 15 Nov — [281AA replay](https://github.com/iller1/cfc-ai-evaluation/tree/0795ea915371f5a96a7e658a44fa9ed0490139c5/replication/cfc-hawm-281aa-local-replay) | Operator-reported private replay and stale-state HTTP rejection; 23-file reproducer. | Recover exact private reproducer if required; distribution terms unresolved. |
| 16 Nov — [281BR Mapping Guard, M23](https://github.com/iller1/cfc-ai-evaluation/tree/0795ea915371f5a96a7e658a44fa9ed0490139c5/replication/cfc-hawm-281br-mapping-guard) | Local isolated backend; mismatched row labels rejected, two direct routes denied. Conclusion/evidence mismatch traversed handoff; one CFC run QUARANTINED, no closure. Not general semantic checking. | Recover M23 candidate and guard sources with recorded identities, evidence register and exact interface. No promotion. |
| 18 Nov — [reference index](https://github.com/iller1/cfc-ai-evaluation/blob/0795ea915371f5a96a7e658a44fa9ed0490139c5/REFERENCE_INDEX.md) | Navigation and preservation of historical evidence. | Retain paths. |
| 21–22 Nov — [P74 / P77–P81-R2-A](https://github.com/iller1/cfc-ai-evaluation/tree/cbf35180dc292ab293ed619b8b303138d08a7224/evidence-copilot) | P74 ZIP frozen, review PR #115; P79 local quote verification, P80 synthetic semantic boundary, P81-R2-A blind-review package. P81-R2-B external review pending, reference freeze HOLD. Evidence Copilot is separate and does not execute native HAWM/CFC. | Recover P79/P80/P81 candidate bytes and any later local checkpoint; no semantic benchmark on unadjudicated labels. |
| 29 Nov — [INT02 historical status](https://github.com/iller1/cfc-ai-evaluation/blob/9e52174cb095c28035968141ad0c8cf8bed68d87/research/int02/PROJECT_STATUS.md) | Recorded operator and synthetic tests, not complete product integration. G5AN external review and downstream evidence gates remain open. | Recover exact latest runtime artifacts and their dependency manifests; do not treat counts as proof of product readiness. |
| 30 Nov–3 Dec — [EQM-01 checkpoint 04](https://github.com/iller1/cfc-ai-evaluation/blob/7954aaf9aa04ceec7665ed54e7d8cc9a6c8831c9/research/int02/EQM01_RESEARCH_CHECKPOINT04_2026-12-03.md) | Research consultation, open evidence obligations; formal experiment NOT RUN. | Keep separate from product release; no formal construction/execution admission. |
| 3 Dec — [Observer Research](https://github.com/iller1/cfc-ai-evaluation/tree/9e52174cb095c28035968141ad0c8cf8bed68d87/research/observer-research) | Separate design/feasibility track; no qualified observer. | No integration implied. |

## Next product gate — PRR-01 (proposed)

Read-only recovery inventory of locally retained product candidates, including ZIP archives, manifests, stage reports, and isolated candidate sources. Locate P79/P80/P81, the M23 guarded backend and INT02 runtime checkpoints; identify newer versions if present. Hash and inspect the selected exact artifacts before declaring a common integration baseline. Establish whether a later product candidate already exists, rather than assuming one must be built. No execution or modification in this gate.

Next, define the minimum reviewer workflow and its acceptance criteria using existing functionality and the accepted UI concept. Establish what is already integrated, which bounded interfaces are compatible, and which gaps genuinely block a safe reviewer release. Separate technical reviewer distribution, market demonstrations and real-world operational authorization. Distribution rights, clean-machine installation, source and data boundaries, reproducible negative controls and truthful UI labels remain required as applicable.

## Invariants

CFC Anchor 0.2.90rc1 / Operator Wrapper v1.23 / P74: FROZEN. M6: HOLD (open research obligation); E2E 0/6 closed; CP15 NOT CONNECTED; real authorization NO; live effect HOLD; operational NO GO. Do not modify or overwrite frozen baselines, historical receipts or private materials. No claim that a complete integrated release exists. No personal state, private source code or executable archives are published by this checkpoint.

## Checkpoint discipline

For every material gate, record date, unique step ID, exact input identities, performed checks and scope, results including negative findings, unresolved conditions, evidence location, and next allowed step. Commit a durable summary to GitHub with explicit evidence class and links to prior versions. Private artifacts stay private until distribution rights and release boundaries are settled; record identities rather than exposing contents. Never silently replace a checkpoint or promote a proposal to a completed test.

This checkpoint consolidates GitHub documentary evidence and the operator's current Windows transcript. Local private runtime inventory has not yet been received; completeness of the recovery map is unverified.
