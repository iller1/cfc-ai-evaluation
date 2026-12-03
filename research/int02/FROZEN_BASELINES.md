# INT02 — frozen baselines and open assurance gaps

The following freezes are local documentary research baselines, not operating-system enforcement or production acceptance.

| Component | Freeze record | Source SHA-256 |
|---|---|---|
| G5L evidence envelope | G5O | 2aeb973d646fef2a7de6d609671871bd2459c89de4284555f16b074f4a26ae19 |
| G5T input boundary | G5W | 445166e8651998497221850e90562fe90808de88f51765de3992c69406a3200e |
| G5AH diagnostic reporting | G5AJ | 25588dc8b39c4d3de699cfb6c78ac889074c6da22427a95f332bf1e842f17589 |

The source identities are local recorded hashes; the files are not represented as published by this document. G5T performance acceptance remains unresolved; G5AH report-origin authenticity remains unestablished. Any changed baseline requires a new candidate and evidence.

| Gap | Status |
|---|---|
| A01 reference authenticity | OPEN |
| A02 reference freshness | OPEN |
| A03 durable rollback protection | OPEN |
| A04 durable replay protection | OPEN |
| A05 raw wire validation | PARTIAL |
| A06 integration with earlier code | NOT TESTED |
| A07 broker runtime | NOT IMPLEMENTED |
| A08 sole transaction writer | NOT ESTABLISHED |
| A09 native VFS binding | NOT TESTED |
| A10 power-loss recovery | NOT TESTED |
| A11 external evaluation | NOT ESTABLISHED |

No operational claims follow from a documentary freeze.
