# Decorative Print Spool Usage Balance Reconcile

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs decorative-print-spool-usage-balance-reconcile decorative-print-spool-usage-balance-reconcile/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Spool/revision aliases, unit g, offset start/end [start,end), opening/closing nonnegative grams, completeLog and zeroUsage boolean. Usage type usage has unique id/event/evidence, scope, decorativeType ornament/display-tag, completed/abandoned state, offset time, grams ≤1e9 with up to 3 decimals.

## Evidence policy
Integer thousandths gram arithmetic, only complete evidence with valid no-usage affirmation computes closing; excess usage held, zero distinct missing. Decorative record only, no machine operation, design, settings or fabrication advice.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No real personal data, copyrighted design, machine operation or settings, filesystem scan, backup/restore action, credentials, external calls or account changes.
