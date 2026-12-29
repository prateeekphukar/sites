# Digital package start node reachability audit

![Original flow](diagram.svg)

Run `node run.mjs digital-package-start-node-reachability-audit digital-package-start-node-reachability-audit/sample.json` and `node --test test.mjs` from code. Independent expected.json provided. Node.js 18+, dependency free; input JSON ≤1 MB and arrays ≤500. Synthetic aliases only.

## Contract
Release/version, unique 3–50 node aliases, declared start and distinct mandatory checkpoint alias, nonempty distinct required targets excluding start and checkpoint. Directed edge type edge id/evidence/from/to and same scope. Duplicate pair, unknown node, invalid scope or missing evidence held/excluded.

## Evidence policy
Graph BFS reports raw reachable, minimum hops, reachable through mandatory checkpoint (start-to-checkpoint plus checkpoint-to-target shortest directed walks), and reachable by bypass (remove checkpoint and traverse). A target reachable only by bypass holds even though generic reachability passes. If a checkpoint route exists, separate bypass is diagnostic rather than automatically invalid. Cycles separately reported, including detached cycle nodes; cycles not themselves a failure. Missing/unclassified edge holds aggregate; no actual navigation, URLs, filesystem or access actions. The sample has an otherwise reachable target C by direct edge but no path from the checkpoint B, plus detached D/E cycle. Add B→C and C→D to create checkpoint routes to all targets; cycle remains. Explicit graph only, no compatibility or security claim.
