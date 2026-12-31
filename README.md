# Red Team Lab Infrastructure Isolation and Governance Auditor

Evaluates an invented lab inventory for isolation, access-control, logging, rollback and data-retention safeguards.

## Problem and scope

Controls around an authorized test environment protect clients and operators. This is exclusively a static inventory assessment: it does not provision infrastructure, open sockets, configure command-and-control, or contact any service.

## What the project demonstrates

Each fixture asset declares its lab zone, external routing state, authentication model, telemetry, snapshots, retention, and owner. High-risk findings cover an outside route or weak administrative access; other findings cover missing logging, unavailable rollback and policy-exceeding retention. Any finding prevents a review-ready result. Risk categories are local lab policy ratings, not CVSS scores.

## Architecture

```text
Invented local JSON fixture -> strict schema validation -> assessment logic -> deterministic JSON report
                                  |                           |
                                  +------ unit tests ---------+
```

- `src/analysis.py`: domain-specific assessment.
- `src/core.py`: shared fail-closed validation of strings, identities, structures and timestamps.
- `src/cli.py`: bounded local JSON ingestion and deterministic reporting.
- `data/synthetic.json`: reproducible invented scenario.
- `reports/example-output.json`: actual output generated from the fixture.
- `tests/test_analysis.py`: positive, negative, and boundary tests.
- `docs/methodology.md`: input contract, limitations and revalidation.
- `.github/workflows/ci.yml`: least-privilege checks with pinned action commits.

## Run locally

Requires Python 3.12+, no third-party packages or network access.

```bash
python -m unittest discover -s tests -v
python -m src.cli data/synthetic.json
```

The CLI exits 2 on invalid input. A successful assessment does not imply that every control passes; inspect the JSON result. This is an offline engineering demonstration, not production penetration testing.

## Method and limitations

See [methodology](docs/methodology.md) and the [generated sample report](reports/example-output.json). All evidence is fictional; no employer/customer data or live targets are included. Validation of the input is not validation of the real world. Authorization decisions, real evidence and risk acceptance remain human responsibilities.
