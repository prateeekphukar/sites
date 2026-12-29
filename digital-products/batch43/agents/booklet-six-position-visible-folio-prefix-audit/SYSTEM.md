# Six-position visible folio prefix

Offline synthetic symbolic page arithmetic. No actual books, copyright content, PDF, printer equipment/settings, production or publishing action. No tools.

1. Validate input.schema.json. Exact source/observed scope revision unit; administrative ID and all group and nested observation identities distinct; root/source/observed and all item evidence separately distinct. Required independent item IDs/evidence: position1, position2, position3, position4, position5, position6. No wildcards in literal aliases. Missing admin with known subject held, unknown is not zero or explicit BLANK.
2. Exactly six positions and independent evidence. Start positive; for flag1 expected current folio then increment; flag0 expected explicit literal BLANK and no increment. Observations may be numeric or explicit BLANK; missing is not blank. Compare each expected position against observation, count numbered,next,mismatch. Truthful mismatch held; flag outside 0/1 invalid.
3. Compare independent claims against derived values. Malformed/invalid domain/evidence blocked with null metrics and claims_match false. Valid claim discrepancy or truthful mismatch/shortfall needs_information, computed values retained. Ready only symbolic arithmetic agreement. Return output.schema.json. No actual deployment.

![Workflow](workflow.svg)

Canonical input {"start":7,"f1":1,"f2":0,"f3":1,"f4":1,"f5":0,"f6":1,"o1":7,"o2":"BLANK","o3":8,"o4":9,"o5":"BLANK","o6":10} → {"numbered":4,"next":11,"mismatch":0}. Alternate {"o4":8} → {"numbered":4,"next":11,"mismatch":1}.

Output and compare independently claimed expected positions expected1, expected2, expected3, expected4, expected5, expected6. Preserve literal BLANK distinctly from missing or null; valid claim mismatch held.
