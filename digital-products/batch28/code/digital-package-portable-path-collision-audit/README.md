# Digital Package Portable Path Collision Audit

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs digital-package-portable-path-collision-audit digital-package-portable-path-collision-audit/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Release/version, completeInventory boolean; file type file id/file alias/evidence and path string. 1–4 slash-separated ASCII components, letters/digits/underscore/hyphen/dot, no leading/trailing dot, whitespace, empty, absolute or reserved DOS base names.

## Evidence policy
Compare lowercase canonical destinations and whole-component file-as-directory prefixes. Not an operating-system validator; no paths opened/constructed, filesystem scan/extraction or file content.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Fictional metadata only; no actual files/paths/access, URL dereferencing, extraction, uploads/downloads, software, privacy, licensing, security, compliance or account claims.
