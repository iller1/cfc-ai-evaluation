# Information Passport — research archive

**Status:** CP-15 local research candidate; **not frozen, not integrated, not production security certification**.

This directory preserves the bounded Information Passport research line developed from the **Counterfeit Continuity** problem: an AI agent may reconstruct a record correctly but present it as if it had been authoritatively retrieved.

> **Content equivalence is not provenance equivalence.**

The prototype tests whether a specific record can be bound to a specific authorized retrieval event and context. It does **not** establish that the source content is true.

## Final recorded checkpoint

- CP-15 candidate/regression: **884/884 PASS**
- acceptance matrix: **36/36**
- separate Local Challenge: **19/19 PASS**
- independently authored CP-15 audit: **65/65** = 62 controls + 3 labelled observations
- CP-15 independent audit: **no new in-scope finding**

These are bounded local synthetic tests, not measured real-world failure rates.

## Directory map

- `reports/` — consolidated CP-01 → CP-15 report and extracted text of the later comprehensive build report
- `cp15/` — final local candidate checkpoint, specification, threat model and implementation snapshot
- `audit/` — CP-15 independent audit, audit tests, observations and Local Challenge report
- `evidence/` — historical artifact index with SHA-256 values and ZIP integrity records
- `history/` — project start note and the CP-14 audit that directly motivated CP-15

## Claim boundary

Information Passport does **not** establish:

- truth of source content;
- trustworthy behavior of a compromised issuer;
- production authentication or key custody;
- durable/cross-process guarantees;
- arbitrary hostile same-process Python isolation;
- production integration with HAWM or CFC;
- authorization to execute downstream actions.

The frozen CFC Anchor `0.2.90rc1`, Operator Wrapper v1.23, prior HAWM work, CASE 001/Mason results and RIDI/Adeeb work are not modified by this archive.

## Historical packages

The exact historical archive names, sizes, SHA-256 values, member counts and ZIP integrity results are preserved in `evidence/EVIDENCE_INDEX.csv`.

Binary ZIP packages and reviewer-outreach correspondence are intentionally excluded from this first public archive commit. The repository therefore preserves the research record and exact archive identities without publishing personal correspondence or duplicating a large chain of nested ZIP artifacts.

## Relationship to later Control Stack work

Later repository work contains separate Evidence Provenance and Audit / Information Passport concepts. Those later modules must not be treated as retroactively changing the CP-01 → CP-15 results recorded here.
