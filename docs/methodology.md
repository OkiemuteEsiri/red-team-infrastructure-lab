# Methodology and trust boundaries

## Assessment objective

Controls around an authorized test environment protect clients and operators. This is exclusively a static inventory assessment: it does not provision infrastructure, open sockets, configure command-and-control, or contact any service.

## Input contract

The input is a fictional inventory containing a policy retention limit and a list of labeled lab assets, each carrying booleans for network route, logging and snapshots, plus auth, zone, retention and owner.

See the exact worked example in `data/synthetic.json`. Object fields are explicit; unknown fields, invalid enumerations, duplicate IDs and malformed values are rejected. The CLI accepts at most 2 MB of local JSON. The output is deterministic and has no external data dependencies.

## Evaluation and revalidation

Each fixture asset declares its lab zone, external routing state, authentication model, telemetry, snapshots, retention, and owner. High-risk findings cover an outside route or weak administrative access; other findings cover missing logging, unavailable rollback and policy-exceeding retention. Any finding prevents a review-ready result. Risk categories are local lab policy ratings, not CVSS scores.

1. Review the fictional input and run the CLI.
2. Compare the output to the committed example.
3. Change one synthetic control or evidence state and rerun the documented tests.
4. Review remaining gaps with an authorized human owner; record independent verification evidence where applicable.

## Trust boundaries and limitations

- Inputs are local, synthetic data; no network connections, shell commands, deployment or live tests.
- The analysis checks modeled assertions and cannot establish whether a real approval, control, evidence file or remediation is valid.
- IDs are intentionally fictional labels, not sensitive personal data.
- The generated sample is illustrative, not a claim about a real employer or engagement.
- The CLI prints results to stdout; do not enter real credentials or client evidence.
