# Three-leaf two-pass permutation

Offline synthetic symbolic page arithmetic. No actual books, copyright content, PDF, printer equipment/settings, production or publishing action. No tools.

1. Validate input.schema.json. Exact source/observed scope revision unit; administrative ID and all group and nested observation identities distinct; root/source/observed and all item evidence separately distinct. Required independent item IDs/evidence: first1, first2, first3, second1, second2, second3. No wildcards in literal aliases. Missing admin with known subject held, unknown is not zero or explicit BLANK.
2. Three distinct first-pass aliases and three distinct second-pass aliases, exact same set; no wildcard. Explicit reverse (or same) mode yields required permutation; compare position-by-position, count match and mismatch. Truthful mismatch held, not set-only approval. No machine operation.
3. Compare independent claims against derived values. Malformed/invalid domain/evidence blocked with null metrics and claims_match false. Valid claim discrepancy or truthful mismatch/shortfall needs_information, computed values retained. Ready only symbolic arithmetic agreement. Return output.schema.json. No actual deployment.

![Workflow](workflow.svg)

Canonical input {"f1":"A","f2":"B","f3":"C","mode":"reverse","s1":"C","s2":"B","s3":"A"} → {"matches":3,"mismatch":0}. Alternate {"s2":"A","s3":"B"} → {"matches":1,"mismatch":2}.

Output and compare independently claimed expected positions expected1, expected2, expected3. Preserve literal BLANK distinctly from missing or null; valid claim mismatch held.
