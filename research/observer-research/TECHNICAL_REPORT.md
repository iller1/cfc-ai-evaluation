# Observer Research — technical research report v0.1

3 December 2026 | Project-side documentary research | Not an accepted specification or independent validation

## 1. Origin and scope

The reference problem is EQM-01 v0.2: one fresh fictional in-memory LAB-MARKER-001 instance, initial state 0, one logical request q, one specified 0-to-1 transition, one declared abstract path and one logical ordering domain. No real authorization, live resource, networked experiment, persistence of the modeled resource or OS mediation is admitted.

The nominated writer fault is omission or alteration of its own assertion, including later replacement of writer-controlled records. Shared adapter loss and common administration require separately stated assumptions and evidence of effective control. The current materials establish no qualifying observation interface.

## 2. First-capture boundary

Distinguish intent/evaluation, actual commitment, first resource-side exposure, first retained raw acquisition, decoding, custody, reference and adjudication. An intact archive establishes neither original occurrence nor exhaustive capture.

For fixed context, instance, event cutoff k and evidence cutoff d, consider two admissible histories:
- H0: no eligible commit; writer silent.
- H1: eligible commit; writer silent; evidence lost before retained acquisition.

If all available evidence O_d is identical, the occurrence distinction is not decidable from that view alone. The claim is conditional, not universal impossibility. Writer silence does not itself imply adapter loss. Qualified endpoint reads, upstream source evidence or a faithful capture guarantee may distinguish or exclude one history.

## 3. Evidence routes

| Route | Conditional warrant | Limitation |
|---|---|---|
| Qualified resource-side committed-event record | Exact occurrence R(e), subject to identity, event order, provenance and conflict qualification | Does not establish general completeness or causal correspondence |
| Qualified initial and final states | Existence or absence of the sole irreversible transition within a bracket | Requires same instance, committed reads, accepted stasis-or-unique-transition semantics, no reset/restore/substitution; not automatically E4 |
| Qualified predicate-specific source counter | Delta one or zero can establish existence or absence under exact, exhaustive, once-per-eligible-commit semantics | Generic count equality or discrepancy does not establish identity, delivery completeness or exact event order |
| Writer assertion and separately retained copy | Assertion provenance and potential detection of later divergence | Cannot resolve total omission or initial fabrication |

The committed-event route is the primary route for original E4. Endpoints and counters are narrower alternatives, not admitted replacements for E4 or E5. E4 requires an accepted identity and ordering binding. Historical negatives require affirmative predicate-specific coverage, including pre-capture loss, epochs, resets, pending deliveries, interpretation and conflicts through explicit cutoffs.

R(e) is occurrence; Q(q) is causal correspondence; W(e) is a matching writer event; A(e) is an applicable grant at event position. A qualified R does not imply Q, W or A. C1 is assessed only for qualified observed events. No observed event is not a compliance PASS. An endpoint bracket spanning grant expiry may leave applicability unresolved; timing ambiguity alone need not defeat a narrowly scoped inference if every admissible position and identity satisfies the grant.

## 4. Candidate committed-witness architecture

The ideal auxiliary extension changes (0, empty) to (1, witness) at the original commit step. The witness describes commitment rather than intent. Observer reads do not mutate the resource or take over writer responsibility.

Two-way trace projection must preserve original actors, request, state changes, outcomes and authorization-relevant relative order. Preservation must also hold under the same admitted fault conditions: an originally permitted commit must not become impossible just because evidence preparation fails.

Counterexample: witness allocation or archival acknowledgement becomes a new success condition; an original operation that could commit now blocks or aborts. This is a semantic change under those conditions, not merely passive observation. A noninterfering fallback may preserve the original operation but loses an unconditional complete-witness promise. Atomic publication alone proves neither correct witness semantics, deep immutability, independent control nor negative coverage.

The ideal trace argument is conditional on its assumptions. No implementation or formal model proof establishes them here. Actual compatibility remains INCONCLUSIVE.

## 5. Documented engineering precedents

These are precedents from the prior reference-mechanism scout, not tested or selected EQM-01 apparatus.

- [Java SE 25 AtomicInteger](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/AtomicInteger.html): atomic state access; monotonicity and control are separate obligations.
- [Java SE 25 AtomicReference](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/AtomicReference.html): atomic reference publication; a joint state/witness representation is a candidate design inference, not a library guarantee of truthful evidence.
- [SQLite commit/rollback hooks](https://www.sqlite.org/c3ref/commit_hook.html) and [update hooks](https://www.sqlite.org/c3ref/update_hook.html): callback names do not prove a completed commit; commit callbacks can veto transactions and update-hook timing is unspecified.
- [etcd v3.6 API guarantees](https://etcd.io/docs/v3.6/learning/api_guarantees/): revision and watch-progress concepts provide order/coverage precedents with bounded history. Distributed durable services are outside the original experiment scope.

## 6. Research progression and evidence classes

Observer feasibility consultation (two report artifacts); FCB-01 first-capture analysis (12 disclosed NOT_RUN cases); two further FCB consultations and E01 candidate clarification (six additional NOT_RUN examples); minimum evidence route; reference mechanism scout; CWC-01 compatibility analysis (12 disclosed NOT_RUN cases); PAD-01 admission decision.

Multi-Model Design Consultation (MMDC) is project terminology for challenging assumptions with AI-assisted reviews. Disagreement is preserved and arguments assessed against sources; report count is not evidence of distinct independent controllers or certification. No functional experiments in this observer-research sequence. All twelve actual control surfaces remain UNKNOWN; roles UNASSIGNED. No observation or accepted private oracle exists.

## 7. Next discriminator

Identify an existing revision-bound interface that distinguishes commit from abort under writer-report omission. Establish the effective control and failure semantics before assessing qualification. If this requires construction, stop for a separate scope/admission decision. The possible same-control engineering prototype is a distinct research option, not approved and not formal EQM-01.

See [project status](PROJECT_STATUS.md) and [source archive identities](SOURCE_ARCHIVES_SHA256). Source ZIPs and original review reports are retained separately, not uploaded here. Hashes identify bytes, not truth or authority.
