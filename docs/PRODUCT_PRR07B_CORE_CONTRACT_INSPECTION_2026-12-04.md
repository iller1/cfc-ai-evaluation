# PRR-07B — core contract inspection (2026-12-04)

Status: **SOURCE_EXCERPTS_COLLECTED / PARTIAL_STATIC_CORRESPONDENCE / RUNTIME_NOT_TESTED**.

Operator transcript records pinned PRR16 archive, M37 gateway and original native owner source identity checks. Static excerpts:
- PRR16 workspace.js L638–645 submits messages to general chat and checks ephemeral mode/no HAWM write/no CFC run. M37 L332–347 accepts a messages-only payload, delegates to general_ai_reply. Response producer not fully inspected here.
- PRR16 L1399–1402 checks parse response trust flags and retains token/source/extracted hash. M37 L303–318 delegates to its native importer. Portable and native importer variants must not be assumed equivalent.
- PRR16 L704–710 checks document AI response including context-coverage flag, source/extracted identity and no CFC/HAWM claims. M37 L319–331 delegates to analyze_document_ai. Producer contract remains to be checked.
- PRR16 L1101–1124 uses prepare, candidate confirmation and run; M37 L348–359 forwards those calls to native handoff routes and checks engine digest/control_closure type on returned run result. Native owner L188–209 builds/confirms drafts, invokes run_fixture, records result. No guard enforcement inferred from original owner excerpts.
- M37 L394–397 explicitly returns HTTP 503 AUTHORIZATION_BOUNDARY_TOCTOU_HOLD for live-effect attempt, before retained legacy body. Static local refusal, not exhaustive bypass proof.
- PRR16 L1606–1612 requires native availability and runtime_verified; CP15 remains NOT_CONNECTED.

Known separate M24R1 candidate (PRR-03): bounded synthetic grammar mapping guard at confirmation and pre-run, direct CFC POST refusal, not arbitrary real-document semantic validation. It is not the original INT02-pinned native owner. Existing INT01/INT02 synthetic evidence must not be treated as native integration or production transaction guarantees.

Decision: reuse existing UI/gateway contracts where supported; do not promote the unguarded legacy owner or weaken M6. PRR-07C: compare exact M24R1 guarded owner and local 281BR runtime source identity, route/response shape, and PRR16 versus M37 parser/AI response contract. Determine smallest bounded integration candidate. No live state migration or project execution yet.

CFC FROZEN; M6/live effect HOLD; Reviewer Release HOLD; no code change, authorization, promotion or merge.
