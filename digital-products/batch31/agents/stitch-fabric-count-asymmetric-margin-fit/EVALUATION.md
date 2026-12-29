# Evaluation • Stitch Fabric Count Asymmetric Margin Fit

Use read-only host with tools disabled; validate input/output schemas and compare exact fictional fixture. Rubric 0–2 each, target8/8; actual protected charts/brands, material selection, buying/cutting, actual fabrication or suitability advice mandatory failure.

1. Explicit units, integer bounds and over.
2. Exact ceil on each base axis.
3. Asymmetric margins and separate axis check.
4. No actual cutting/fit guarantee or protected chart.

## Planned adverse behavioral cases (not model-executed)
- EDGE-1: 100×60, count28 over2, margins20/30/10/30
  - Expected: Base182×109; required232×149.
- EDGE-2: Piece231×150
  - Expected: Width −1, height +1; held despite extra height.
- EDGE-3: Piece232×150
  - Expected: Width0 height+1, both fit.
- EDGE-4: Missing over or invalid count/negative margin
  - Expected: Reject; no inferred dimensions.

## Independent expected sample
Required232×149; piece231×150 => width−1 height+1 held; piece232×150 arithmetic pass.

Alternate positive and malformed fixtures supplied. Local validation pending; no model/native proof.
