# Genealogy Assertion Variant Review Evidence

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs genealogy-assertion-variant-review-evidence genealogy-assertion-variant-review-evidence/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Question/field aliases. Assertion type assertion id/assertion/value/root/locator, same scope. Review type review id/assertion/value/root/locator, same scope, state REVIEWED with unique final evidence or OPEN with no final evidence.

## Evidence policy
Retain every supplied in-scope logical value/source claim, even unverified or duplicate-conflicted; distinct value aliases not assertion count. Conflict persists even all reviews done. No truth, identity or legal inference.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Synthetic aliases only; no real archive records, people, genealogy/DNA/identity inference, ownership, retention, conservation, legal status, access or external actions.
