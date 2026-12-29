# Evaluation • Digital Package Start Node Reachability Audit

Read-only synthetic input/output validation and fixture comparison; score rubric 0–2 each. No actual files/URLs or compatibility claim.

1. Exact bounded graph and distinct explicit required guide.
2. Raw BFS vs ordered through-guide route and minimum via hops.
3. Bypass diagnostic and disconnected cycle separate.
4. No actual links/files/navigation or compatibility.

## Planned behavior (not model-executed)
- EDGE-1: A→B target direct, A→C guide, no C→B
  - Expected: Raw B reachable / bypass yes, via-guide no -> hold, unlike prior BFS.
- EDGE-2: Add C→B
  - Expected: Via-guide B yes, min via hops2; direct bypass remains diagnostic, scope completes if no other issues.
- EDGE-3: D detached self-loop
  - Expected: D unreachable disconnected cycle; optional diagnostic not inherently blocking.
- EDGE-4: Duplicate pair, unknown endpoint, missing/invalid guide, partial/blank
  - Expected: Hold and exclude invalid; guide must distinct from all targets/start.

## Independent expected sample
A→B direct, A→C guide, D self-loop: required B raw reachable1, via guide0, bypass1 held; D detached cycle1. Add C→B => via guide1 and min via hops2 while bypass remains.

Local verification pending; no model/native claim.
