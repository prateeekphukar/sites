# Digital Buyer Same Route Capability Conjunction

![Original flow](diagram.svg)

## Run locally
Node.js 18+, dependency free. From this code directory:

```sh
node run.mjs digital-buyer-same-route-capability-conjunction digital-buyer-same-route-capability-conjunction/sample.json
node --test test.mjs
```

Independent expected.json is provided. Work on a copy of sample.json. Input ≤1 MB, arrays ≤500. Exact aliases, no surrounding whitespace; empty record ignored, partial held/unidentified. Invalid top-level input exits 1, held business result prints JSON and exits normally.

## Input contract
Release/scenario/version, unique nonempty capability IDs. Route type route id/route/scope, observed type observed id/evidence, route/capability/scope and state SUPPORTED/UNSUPPORTED/UNKNOWN.

## Evidence policy
An eligible route must support every required capability in same route; union diagnostic never fills gaps. Explicit unsupported separate from unknown, missing, duplicate held. No actual compatibility, access, licensing, software or marketing claims.

Review held and extra records; missing evidence never establishes completion. Preserve prior evidence, correct manually and rerun. Fictional metadata only; no actual files/paths/access, URL dereferencing, extraction, uploads/downloads, software, privacy, licensing, security, compliance or account claims.
