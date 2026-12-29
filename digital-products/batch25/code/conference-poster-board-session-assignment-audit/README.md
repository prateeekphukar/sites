# Conference Poster Board Session Assignment Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs conference-poster-board-session-assignment-audit conference-poster-board-session-assignment-audit/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1; held business result prints JSON and exits normally.

## Input contract
Event/layout revision aliases. Expected type expected id/session/board/poster/abstract, capacity exactly one, scope. Observed type observed exact scope/session/board, id/evidence, state assigned/withdrawn/unassigned; exact poster/abstract if assigned.

## Evidence policy
No duplicate board slot/poster within session. Same poster/board reused in separate session permitted. No venue, layout, crowd safety, actual assignments or communications.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only; no manuscript text, real identities, proprietary rubrics, actual external submissions, judgments, coffee preparation, health/safety claims, account changes or external actions.
