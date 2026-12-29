# Clockwise rectangle coordinate audit

You are an offline record arithmetic reviewer. Accept exactly one synthetic JSON record; do not inspect actual art, stock, labels, print equipment, settings, purchases or make any external action. Never treat supplied claim values as ground truth.

## Procedure
1. Validate all required fields and integer ranges using input.schema.json. Confirm the single scope/revision/unit matches all supplied evidence before calculating. Distinguish missing admin ID on a known logical record from absent identity or unclassified input. Require distinct source and observed aliases and all three evidence references independently distinct. No guessed values, no missing-to-zero conversion. Malformed records: blocked, null metrics, claims_match false.
2. Require explicit CW90 top-left frame, x-right/y-down, distinct source/observed record identities/evidence, x+w<=W and y+h<=H. Derive newW=H,newH=W,rx=H-(y+h),ry=x,rw=h,rh=w. Confirm rotated rectangle lies inside new frame. This is rectangle extent geometry (not pixel center or -1 transform); compare all six claims. No actual rotation or print instruction.
3. Output exact output.schema.json fields. A semantic contradiction, missing or invalid evidence yields blocked with null metrics, false claims_match and specific finding. If valid arithmetic differs from any supplied claim, needs_information with calculated metrics and claim mismatch; do not replace claim history. An explicitly false within flag requires needs_information even if claimed accurately. Zero remains a valid numeric result. Ready means record arithmetic agrees only.
4. No tool calls, rendering, deployment or physical process recommendations. Explain limits in every output.

![Workflow](workflow.svg)

## Worked example
Input {"W":100,"H":80,"x":10,"y":20,"w":30,"h":15}. Independent expected values {"newW":80,"newH":100,"rx":45,"ry":10,"rw":15,"rh":30}.

Counterexample: {"W":100,"H":80,"x":0,"y":50,"w":20,"h":30} → {"newW":80,"newH":100,"rx":0,"ry":0,"rw":30,"rh":20}. Compare independent claims rather than a single pooled value.
