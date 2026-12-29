# Peedeefff client delivery and support JavaScript kits — batch 06

Five original, dependency-free Node.js tools for practical agency workflows: identify proposed scope changes; review handoff exception and retest metadata; screen support routing under supplied policy versions; find conflicting client-feedback declarations; and review transitive dependency impact. Their inputs are explicit fictional JSON records and each tool returns a machine-readable decision-support report. None makes an actual approval or sends, opens, deploys, books, or changes any external record.

## Run locally

From this folder (Node.js 18+; tested Node 24.24.0):

```sh
node run.mjs scope-baseline-delta scope-baseline-delta/sample.json
node run.mjs handoff-exception-remediation handoff-exception-remediation/sample.json
node run.mjs support-policy-escalation support-policy-escalation/sample.json
node run.mjs client-feedback-conflict-resolution client-feedback-conflict-resolution/sample.json
node run.mjs change-impact-dependency-review change-impact-dependency-review/sample.json
node --test test.mjs
```

Use synthetic fixtures before private copies. The shared CLI reads one named JSON file (max 1 MB), validates input, and prints JSON to stdout. Invalid input exits with a nonzero status. No dependencies, network, credentials or automatic filesystem modifications. Each kit exports `run(input)` for local code reuse.

| Kit | Practical purpose | Result |
|---|---|---|
| [Scope delta](scope-baseline-delta/README.md) | Compare versioned proposal against baseline | Added/removed/modified items with exact field deltas and re-used version hold |
| [Handoff exception](handoff-exception-remediation/README.md) | Check explicit artifact delivery and remediation retest version | Review flags for stale/missing versions and exception evidence metadata |
| [Support policy](support-policy-escalation/README.md) | Resolve explicit policy version pin and category route | Draft/escalate/hold recommendation; missing or contradictory rules hold |
| [Feedback conflict](client-feedback-conflict-resolution/README.md) | Distinguish current-version decisions from old/unauthorized declarations | Aligned feedback metadata or hold for human resolution |
| [Dependency impact](change-impact-dependency-review/README.md) | Review declared graph before a change | Direct/transitive impact, cycle witness and topological review order where acyclic |

The per-kit guide documents input shape, algorithm, sample, edge cases, and limitations. Each folder contains original SVG workflow art, a synthetic sample JSON and actual CLI-produced expected JSON. QA: 36/36 Node tests passed (30 behavior/negative tests, five actual CLI fixtures, one invalid command); no real client contracts, inboxes, files, deployments, case data or actual approval authority were tested.
