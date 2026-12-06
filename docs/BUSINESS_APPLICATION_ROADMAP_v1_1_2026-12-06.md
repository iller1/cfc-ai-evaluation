# CFC business application roadmap v1.1 — 2026-12-06

Status: operator-approved planning revision. Supersedes v1.0 for planning purposes; v1.0 remains preserved at commit 58ba4cc20847648953f54408b5f68fa4e146ea0f. Not a release, certification, market validation, data intake approval or execution authorization.

## Goal and product separation
Demonstrate measurable value in identifying and limiting unjustified closure in a defined business workflow. Human Tester v0.1 remains educational, not an organizational risk assessment. Workflow Evaluator is a separate offline diagnostic tool. CFC × HAWM is the developing bounded control product. Frozen CFC Anchor and Operator Wrapper remain unchanged; M6 HOLD, CP15 NOT_CONNECTED, Reviewer Release HOLD.

## Change from v1.0
Technical development and business discovery proceed in parallel. Discovery does not depend on Reviewer Release and does not authorize receiving customer records, integrating production systems or executing actions. Pilot entry remains conditional on technical readiness and separate data authorization. Customer support/refund decisions are the first hypothesis, not validated demand.

## Track A — technical development
A1. PRR14E: fresh isolated candidate, synthetic document only, real Windows browser and local model; exact source association, explicit human confirmation/rejection, negative and stale cases, state/ledger reconciliation. Preserve PRR13G data; no migration until compatibility verified. Retain failed outputs as evidence.
A2. Product reliability: bounded persistent ordinary chat, source availability and retention, graceful shutdown, fail-closed interrupted-write and inconsistent-state recovery, no replay of authorized operations, end-to-end regression and reproducible package.
A3. Reviewer Release: external person follows installation and reproduction instructions, with dependencies, known limits and raw evidence; unresolved findings recorded. Local test counts do not authorize promotion.
A4. Workflow Evaluator MVP: design may proceed alongside A1-A3. Local read-only structured case import; decision-time information, object/scope, provenance, time, conflict, policy, epistemic state separate from action authorization. Reference labels require independently reviewed evidence/policy, adjudication or UNRESOLVED, not model consensus. Reject malformed input. Run frozen CFC only on verified supported mappings; otherwise NOT_APPLICABLE/UNRESOLVED. Record unsupported mappings, per-case outputs, denominators, failures and reproducible manifest.
A5. Benchmark: proposed 20-30 development and at least 50 held-out cases for initial feasibility; correct closure, premature closure, justified no-closure, false stop, identity/time/source-dependence/authorization/history errors. Freeze labels/scoring before holdout, avoid leakage, report paired outcomes and uncertainty. These targets do not establish statistical power.

## Track B — business discovery
B1. Identify 3-5 potential discovery partners and conduct voluntary problem interviews now; no assumption of existing interest. Ask about decision workflows, evidence availability, closure errors, consequences, review workload, current controls and pilot feasibility. Use synthetic examples and Human Tester only as educational aids.
B2. Record observations separately from assumptions; identify process owner, plausible baseline, observable outcome and practical constraints. No collection of customer records, confidential logs or credentials during discovery.
B3. Select one workflow and prospective offline pilot partner based on observed need and feasibility. Agree evaluation questions, reference-label procedure and proposed success criteria before testing. If demand or data feasibility is absent, revise workflow choice rather than expanding the platform speculatively.
B4. Expand outreach toward 100 companies only as a feedback objective, not a committed pipeline or prerequisite for first pilot. No claim of readiness, effectiveness or ROI during discovery.

## Fixed MVP scope
1. Import structured cases and historical AI outputs.
2. Identify source, scope, time and information boundaries.
3. Preserve working state, conflicts and unresolved items in HAWM.
4. Evaluate closure only within verified CFC contracts.
5. Explicit human review of proposed state changes.
6. Export a reproducible diagnostic report with evidence, discrepancies and limitations.

Deferred: production CRM/ERP integrations, automated customer actions, multi-tenant accounts, elaborate dashboards and unrelated research extensions. Security or correctness defects affecting this scope remain blockers, not deferred features.

## Convergence — offline pilot and commercial gates
Both tracks must satisfy their relevant entry conditions: bounded reviewer-ready implementation with unresolved critical defects addressed; independently reproducible evidence; tested evaluator and verified mappings; consented partner, defined scope, reference labels and agreed data access/security/retention/reviewer responsibilities. Before any real record intake, verify lawful authorization, minimization and privacy/security arrangements. No production decisions, CRM writes or customer actions.

Compare existing AI and bounded evaluation on the same cases; measure premature closure, false allow, false stop, unresolved retention, evidence fidelity, review workload, latency and observed or explicitly estimated costs. Define denominators, abstentions, unsupported cases and success thresholds before scoring. Initial value question: can the evaluator identify a material decision error missed by the existing process, with traceable evidence and justified reference assessment? A single case supports only a case-level finding, not population efficacy or ROI. Negative and inconclusive results retained.

Commercial readiness remains HOLD pending pilot evidence, operational security, deployment/maintenance, legal/data protection and integration/authorization boundaries.

## Immediate next actions
Technical: PRR14E-R1 using exact candidate ZIP SHA256 77457192c6ac109e767e5b240e86c65e850e53f526d44942038bb32856da59ab, fresh test state and explicit --local-ai --hawm-ai --document-hawm-lab --test-stdin-stop. Inspect pending source-bound proposal in browser before human review. Do not migrate existing memory or modify frozen components.
Business: prepare a short discovery interview guide and identify initial prospects; no outreach sent or partner secured by this revision.

Evidence before claims; authorization before execution.
