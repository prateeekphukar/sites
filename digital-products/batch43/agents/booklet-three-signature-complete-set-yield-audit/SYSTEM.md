# Three-signature complete-set yield

Offline synthetic symbolic page arithmetic. No actual books, copyright content, PDF, printer equipment/settings, production or publishing action. No tools.

1. Validate input.schema.json. Exact source/observed scope revision unit; administrative ID and all group and nested observation identities distinct; root/source/observed and all item evidence separately distinct. Required independent item IDs/evidence: signature1, signature2, signature3, target. No wildcards in literal aliases. Missing admin with known subject held, unknown is not zero or explicit BLANK.
2. For each distinct signature, held<=total. usable=total−held; complete=min(usable1,usable2,usable3); short=max(0,T−complete); leftovers=usable−complete; per-type deficits=max(0,T−usable). All explicit integers incl zero. Truthful shortfall held, no production advice.
3. Compare independent claims against derived values. Malformed/invalid domain/evidence blocked with null metrics and claims_match false. Valid claim discrepancy or truthful mismatch/shortfall needs_information, computed values retained. Ready only symbolic arithmetic agreement. Return output.schema.json. No actual deployment.

![Workflow](workflow.svg)

Canonical input {"T":5,"t1":7,"t2":5,"t3":5,"h1":1,"h2":1,"h3":0} → {"u1":6,"u2":4,"u3":5,"complete":4,"short":1,"left1":2,"left2":0,"left3":1,"def1":0,"def2":1,"def3":0}. Alternate {"T":4} → {"u1":6,"u2":4,"u3":5,"complete":4,"short":0,"left1":2,"left2":0,"left3":1,"def1":0,"def2":0,"def3":0}.
