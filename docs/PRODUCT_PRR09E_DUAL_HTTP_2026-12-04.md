# PRR-09E — restricted dual HTTP integration (2026-12-04)

Operator-reported **RESTRICTED_DUAL_HTTP_PASS_22_OF_22**, source identities 37/37, 26 forwarded native HTTP requests. Script SHA-256 02c8938828f12b7f8a084a48e9571db0428d8be68520f1b5d40c3b103adfc7bc.

All 22 checks passed: three UI byte checks; native status static identity; empty state; pending chat and inbox; human review and stale review refusal; rejection; mapping draft, propagated upstream refusal, confirmed mapping without CFC, pre-forward run hold, stale mapping refusal, mapping rejection; export/state match; legacy and unauthenticated routes held; real native HTTP forwarding; no forbidden calls; servers stopped; pinned sources unchanged. No real model, CFC execution or browser test.

The 102 passed checks across PRR08B, PRR08E, PRR09D and PRR09E are separate scoped suites, not full product regression. Test-only route restrictions do not demonstrate unrestricted gateway security.

Next PRR09F: browser observation against same pinned components, restricted native chat, proposal review, synthetic file import only; general AI disabled deliberately, no document binding, mapping execution or external provider. Harness SHA-256 bad1fba9ea89af90edc6c3ec8f098e11f6b20af30b48051c94bacc4ad9d4d03c, syntax checked, not executed against Windows candidate. UI confirmation and rejection of unresolved proposals, mode retention and import to be observed. CFC FROZEN; M6 HOLD; CP15 NOT_CONNECTED; Reviewer Release HOLD. No merge.
