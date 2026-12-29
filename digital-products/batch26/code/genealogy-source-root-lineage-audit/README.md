# Genealogy Source Root Lineage Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs genealogy-source-root-lineage-audit genealogy-source-root-lineage-audit/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Question alias and minimumRoots 1–50. Root type root id/root/locator/evidence and question. Citation type citation id/citation/root/locator/evidence, question, kind ROOT/DERIVATIVE; DERIVATIVE requires independent lineageEvidence; ROOT locator equals declared root.

## Evidence policy
Count each documented root once even many citations. Invalid/duplicate/unknown held. Synthetic source-root records do not prove independence, truth or identities.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic aliases only; no real archive records, people, genealogy/DNA/identity inference, ownership, retention, conservation, legal status, access or external actions.
