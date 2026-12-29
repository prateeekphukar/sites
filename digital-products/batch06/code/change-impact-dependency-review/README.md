# Change Impact and Dependency Graph Review

**Practical use:** An agency maintainer wants a small causal dependency map before changing a reusable artifact; an informational graph walk can show direct and downstream dependents, including cycles that make a simple topological review order impossible.

![Original workflow](diagram.svg)

```sh
node run.mjs change-impact-dependency-review change-impact-dependency-review/sample.json
```

## Input shape

- `nodes`: 1–500 unique case-sensitive component IDs, e.g. quote-form.
- `edges`: 0–5,000 unique {from,to} pairs, each endpoint a known node. Direction is strictly **prerequisite → dependent**. Self-loop is valid input representing a cycle. Duplicate edges and unknown nodes are rejected.
- `changed`: 1–500 unique known nodes. Use a declared graph from authorized data; no file or repository scanning takes place.

## Output

Multi-source breadth-first graph search finds reachable dependents and minimum hops from any changed seed. Seeds themselves are listed separately even if another seed reaches them. Reachability counts an affected item once; hop 1 is direct and larger hop counts transitive. All nonreachable nodes are listed. A graph-wide topological-sort check finds cycles anywhere, not only affected nodes; if cyclic, return a specific closed-path witness and no graph order. Acyclic graphs include one deterministic valid topological order for review, not necessarily the only order. Nodes preserve supplied order where tie-breaking is needed.

Synthetic example: contract → pricing-table → quote-form → checkout-help and unrelated profile. Changing pricing-table impacts quote-form (one hop) and checkout-help (two), no cycle. Three total affected nodes including changed seed.

**Review boundary:** Graph reachability depends entirely on completeness and correctness of declared edges. No change execution, deletion, deployment, code analysis, impact guarantee, scheduling or graph-driven automatic actions. This differs from a scope comparison by reasoning about downstream graph paths and graph cycle structure.
