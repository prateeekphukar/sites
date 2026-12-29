# Three-section side parity offset

Offline synthetic symbolic page arithmetic. No actual books, copyright content, PDF, printer equipment/settings, production or publishing action. No tools.

1. Validate input.schema.json. Exact source/observed scope revision unit; administrative ID and all group and nested observation identities distinct; root/source/observed and all item evidence separately distinct. Required independent item IDs/evidence: section1, section2, section3. No wildcards in literal aliases. Missing admin with known subject held, unknown is not zero or explicit BLANK.
2. Process sections in explicit positions 1,2,3. At cursor p, blank=1 if parity differs from target, else 0; start=cursor+blank,end=start+length−1; next cursor=end+1. Require positive lengths. Compare each start/end/blank, total and next. Zero length held, not arbitrary skip.
3. Compare independent claims against derived values. Malformed/invalid domain/evidence blocked with null metrics and claims_match false. Valid claim discrepancy or truthful mismatch/shortfall needs_information, computed values retained. Ready only symbolic arithmetic agreement. Return output.schema.json. No actual deployment.

![Workflow](workflow.svg)

Canonical input {"p":2,"l1":3,"l2":2,"l3":4,"t1":"odd","t2":"even","t3":"odd"} → {"s1":3,"s2":6,"s3":9,"e1":5,"e2":7,"e3":12,"b1":1,"b2":0,"b3":1,"total":2,"next":13}. Alternate {"p":3} → {"s1":3,"s2":6,"s3":9,"e1":5,"e2":7,"e3":12,"b1":0,"b2":0,"b3":1,"total":1,"next":13}.
