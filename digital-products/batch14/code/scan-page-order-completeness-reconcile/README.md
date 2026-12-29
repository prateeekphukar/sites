# Scan page order completeness reconcile

**Local metadata-only evidence reconciliation.** Synthetic aliases only.

![Workflow](diagram.svg)

## Run
From the code directory, Node.js 18+ (no installation or keys):

```sh
node run.mjs scan-page-order-completeness-reconcile scan-page-order-completeness-reconcile/sample.json
node --test test.mjs
```

The independent hand-calculated full result is `expected.json`. Copy `sample.json` separately and edit that copy; no files modified by the utility. JSON result is printed to stdout, input failure to stderr with exit 1. Held rows are data results, not process failures.

## Input and policy
Declare document/version alias and expected page count 0–500. Each record has same document/version, sourceOrdinal, exportPosition, unique evidence.

One-based integer positions must each be complete and exactly ordered. Duplicates, extras/out-of-bounds, gaps, wrong version and zero expected are held. No actual scan reading, OCR or file editing.

## Operating checklist
1. Freeze the declared scope/version and collect the evidence references offline; do not substitute guessed values.
2. Run with a synthetic sample first, then a minimized alias-only local input.
3. Review all holds and coverage; held records do not certify completion. Resolve in original records, keep prior evidence, rerun.
4. Save output separately if needed, and compare versions manually. Never enter actual personal data, credentials, or protected content.

Limits: input ≤1 MB, arrays ≤500 entries. This is not a compliance or completeness guarantee beyond the supplied data. No network, external actions, or account access.
