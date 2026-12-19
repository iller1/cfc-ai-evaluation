# CFC Integration Layer

Status: **EXPERIMENTAL RELEASE CANDIDATE — RC6 FROZEN**

Current candidate: `CFC Enterprise Pilot v1.0 RC6` (Integration Layer `0.4.1rc4`, Demonstrator Pilot Patch 4).

- [RC6 candidate checkpoint](../checkpoints/CFC_ENTERPRISE_PILOT_RC6_2026-12-18.md)
- [Author-led Windows technical acceptance](../checkpoints/CFC_ENTERPRISE_PILOT_RC6_WINDOWS_ACCEPTANCE_2026-12-18.md)
- [Independent tester invitation](TESTER_INVITATION.md)

**Public binary availability: HOLD.** The RC6 archive is retained separately, not currently available from GitHub Releases. Do not substitute the earlier public Integration v0.4 RC1 or Enterprise Pilot RC2. The RC6 archive must match SHA-256:

`d89bf76b01ab0142aa91ee70b7037932436d1aed557227df07553756d67f33a5`

After authorized distribution, extract the exact archive into a fresh directory and follow its root `START_HERE.md`. Verify the bundle first; use its documented standard-library-first route (`run_local.py doctor`) for initial diagnosis, or the conventional offline wheel installation where supported. Do not use the historical public browser server. Record any failure, including installation failures, rather than silently substituting a different route.

Only synthetic, offline, read-only/non-authorizing evaluation is in scope. Company distribution and production use are not approved. The author-led Windows acceptance does not establish independent human usability.

The Integration Layer is a separate productization layer over frozen `CFC Anchor 0.2.90rc1`.

It does **not** modify the frozen controller.

## Purpose

Reduce first-use integration friction while preserving explicit evidence-state mapping and access to the frozen controller audit result.

Target developer path:

```text
company workflow
→ explicit mapping
→ CFC Integration Layer
→ frozen CFC Anchor 0.2.90rc1
→ ALLOW / STOP + state + reason + raw audit result
```

## Developer-facing interface

Three-line Python example:

```python
from cfc_integration import CFC
result = CFC.check("APPROVED", ["verified", "missing"], required=2)
print(result)
```

The RC also provides:

```bash
cfc-doctor
cfc-demo
cfc-check case.json
cfc-map policy.json record.json
```

## Normalized evidence vocabulary in the bounded RC

- `verified`
- `negative`
- `missing`
- `stale`
- expected / wrong scope
- explicit independence and lineage controls

The declarative mapper currently supports bounded explicit rule types such as boolean fields, enums, expiry dates, and exact scope equality.

## Important boundary

The Integration Layer does not automatically understand contracts, law, business policy, or raw enterprise data.

A host workflow still needs an explicit mapping from its own evidence semantics to normalized CFC inputs.

No production-readiness, legal-accuracy, regulatory-compliance, commercial-ROI, or universal plug-and-play claim is made.

## External usability gates

These remain open:

- `TIME_TO_FIRST_CFC_DECISION <= 15 minutes` — **NOT YET VERIFIED**
- `TIME_TO_FIRST_DOMAIN_MAPPING <= 30 minutes` — **NOT YET VERIFIED**

Both require previously unfamiliar external developers.

See:

- [Historical v0.4 release candidate record](RELEASE_CANDIDATE.md) (retained evidence, not the current candidate)
- [Claim boundary](BOUNDARY.md)
- [External usability tests](USABILITY_TESTS.md)
