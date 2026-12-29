# Translation Glossary Required Term Review Coverage

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs translation-glossary-required-term-review-coverage translation-glossary-required-term-review-coverage/sample.json
node --test test.mjs
```

An independently specified expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial record held or explicitly unidentified. JSON output printed; invalid top-level input exits 1, held business result exits normally.

## Input contract
Job/documentRevision/glossaryRevision/sourceLanguage/targetLanguage aliases and effective/cutoff YYYY-MM-DD inclusive. Expected type expected id/term and full scope plus required/optional policy. Observed type observed same scope and id/evidence/date, outcome approved-match/mismatch/not-reviewed.

## Evidence policy
Exact aliases and both revisions; missing distinct from observed mismatch/not reviewed, optional absent excluded. No actual terminology, translation, quality certification or personal data.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic metadata only. No personal data, protected content, credentials, external calls or account changes.
