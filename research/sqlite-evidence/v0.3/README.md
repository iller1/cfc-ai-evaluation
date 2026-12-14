# Sound Effect Counting under Incomplete Execution Evidence: A Bounded SQLite Study

Krzysztof Śliwka — 14 December 2026. Research note v0.3, candidate for human review.

[Download the complete reproducibility and review package](SQLite_Evidence_Review_v03.zip) (SHA-256: `f1babe5ef6b227436a00853050debf9ffda892f86b13425ddf08d437ed4f7ff8`).

The package contains a five-page manuscript, the unchanged original v0.1 protocol, Python source and retained SQLite data in a nested archive, a read-only verification utility and an AI-assisted review adjudication. Start with the PDF.

## Reproduce

Extract the outer ZIP. To check the retained original study, run:

```sh
python -I verify_retained.py SQLite_Evidence_Study_v01.zip
```

Extract the nested original ZIP into a separate directory. From that directory, run:

```sh
python -I study.py reproduced_run
```

Requires Python 3 and SQLite supporting STRICT tables (3.37 or newer); standard library only. The output directory must be new. Do not use optimization flags. See the included README and protocol for scope and comparison instructions.

## Evidence boundary

Five constructed cases; three correct definitive judgments and two abstentions under the stated assumptions. Two definitive judgments depend on stipulated generation coverage. G1 and G3 have identical reduced evaluator inputs but different actual counts; the full retained databases are distinguishable. No statistical reliability estimate, novelty claim, independent human validation, or M6 admission/execution is asserted. CFC baselines remain frozen. The original nested archive is preserved byte-for-byte; historical private-review labels and timestamps are retained as provenance, not as current distribution instructions.
