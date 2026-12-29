# Peedeefff · Moving, shared gear and meter review code kits (Batch 09)

Six local JavaScript command-line utilities with independent synthetic sample input/output, tested operational logic, diagrams and detailed guides. Runs on Node.js 18+, no dependencies or account, no network. Original implementation, no commercial template code copied. The tools output JSON for analysis, not automatic delivery, approval, reservation, purchase, inspection or utility billing decisions.

| Kit | Use |
|---|---|
| [Box arrival reconciliation](move-box-arrival-manifest-reconcile/README.md) | Dispatch/arrival exceptions by unique box |
| [Condition evidence pairing](move-item-condition-evidence-pair/README.md) | Missing, reused and changed condition records |
| [Home essentials assignments](shared-home-essentials-assignment-conflict/README.md) | Shared purchasing commitment collisions or gaps |
| [Shared gear loan capacity](shared-gear-loan-capacity-check/README.md) | Quantity-aware confirmed peak and shortfall intervals |
| [Gear return inspection](gear-return-inspection-clearance/README.md) | Component return evidence completeness and loan holds |
| [Utility meter discrepancy](utility-meter-reading-discrepancy/README.md) | Same-meter/unit/period observation comparison |

Run a sample from this directory:

```sh
node run.mjs shared-gear-loan-capacity-check shared-gear-loan-capacity-check/sample.json
node --test test.mjs
```

Create a separate input JSON from the sample. Identifiers are exact trimmed, case-sensitive aliases, dates must be valid, timestamps must include zone offset, quantities constrained to safe integers; each row collection is capped at 500 records and the CLI input at 1 MB. Invalid field/record shapes reject entire input (nonzero exit); meaningful uncertainty/duplicate evidence returns explicit hold where applicable. Do not interpret zero rows as a complete audit. CLI prints supplied-derived output to standard output; keep real records, aliases and terminal output private. No verified production deployment.
