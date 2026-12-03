# Observer Research — Independent State Transition Observation

**Research track | Design and feasibility | 3 December 2026**

What if an event occurs, but the evidence is never captured?

A system may correctly verify every available record and still have an incomplete account of the underlying events. This research track investigates how evidence of a committed state transition can be acquired independently of a writer's own report, under an explicitly bounded fault and trust model.

The track emerged from CFC/HAWM and INT02 / EQM-01 research. It is separate from the frozen controller and authority work. It is not a new operational CFC component, an approved EQM-01 extension or a claim of independent validation.

## Research questions

- Where can the first evidence of a committed transition be produced?
- What could suppress or alter that evidence before its first retained acquisition?
- Can qualified endpoint observations or a predicate-specific source counter establish occurrence without a complete event log?
- Can observation be added without changing the original writer's responsibilities, outcomes or authorization-relevant order?
- Which claims require positive evidence, and which require affirmative historical coverage?

## Documents

| Document | Purpose |
|---|---|
| [Technical research report](TECHNICAL_REPORT.md) | Findings, conditional arguments, alternatives and limitations |
| [Project status and next steps](PROJECT_STATUS.md) | Admission boundaries, evidence gaps and next decision |
| [Source archive register](SOURCE_ARCHIVES_SHA256) | Exact identities of preserved local materials |

Background: [INT02 research checkpoint 04](../int02/EQM01_RESEARCH_CHECKPOINT04_2026-12-03.md), [draft PR #118](https://github.com/iller1/cfc-ai-evaluation/pull/118).

**Status:** documented design candidates; no implemented or qualified observer. Formal EQM-01 NOT RUN; construction/execution HOLD; operational NO GO. CFC Anchor 0.2.90rc1 and Operator Wrapper v1.23 remain frozen.

Evidence before claims. Authorization before execution.
