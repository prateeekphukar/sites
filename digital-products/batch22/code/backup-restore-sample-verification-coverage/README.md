# Backup Restore Sample Verification Coverage

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs backup-restore-sample-verification-coverage backup-restore-sample-verification-coverage/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Run/revision/snapshot aliases. Expected type expected id/sample and same scope, nonnegative integer bytes ≤1e12 and synthetic fingerprintLabel. Observed type observed same plus unique id/evidence, state retrieved/not-retrieved, bytes/label when retrieved only.

## Evidence policy
Explicit zero bytes valid, missing not zero. Match exact supplied labels (not digest), mismatch/not-retrieved distinct from missing. No hash calculation, filesystem access, actual restore, recovery or security assurances.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No real personal data, copyrighted design, machine operation or settings, filesystem scan, backup/restore action, credentials, external calls or account changes.
