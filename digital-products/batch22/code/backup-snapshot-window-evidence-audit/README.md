# Backup Snapshot Window Evidence Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs backup-snapshot-window-evidence-audit backup-snapshot-window-evidence-audit/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Dataset/revision; expected type expected id/window, required/optional policy, offset start/end. Observed type observed id/window/scope,evidence,time,state succeeded/failed/not-run; unique snapshot alias for succeeded only.

## Evidence policy
Half-open boundary, adjacent allowed, overlapping declared windows held. Failed/not run distinct from missing. No actual backup, filesystem scan, scheduling, configuration, security or compliance assurance.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No real personal data, copyrighted design, machine operation or settings, filesystem scan, backup/restore action, credentials, external calls or account changes.
