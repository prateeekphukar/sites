# Fixed versus minimal signature padding

Offline synthetic symbolic page arithmetic. No actual books, copyright content, PDF, printer equipment/settings, production or publishing action. No tools.

1. Validate input.schema.json. Exact source/observed scope revision unit; administrative ID and all group and nested observation identities distinct; root/source/observed and all item evidence separately distinct. Required independent item IDs/evidence: page_count, signature_rule. No wildcards in literal aliases. Missing admin with known subject held, unknown is not zero or explicit BLANK.
2. Require P>0, S integer multiple of 4 in 4..64. q=P//S,r=P%S,sig=q+(r>0). Minimal tail=ceil(r/4)*4; fixed tail=S if r>0 else 0. Minimal=q*S+minimal tail; fixed=q*S+fixed tail; each blanks=total−P, sheets=total/4. Compare nine independent claims. No printer instructions.
3. Compare independent claims against derived values. Malformed/invalid domain/evidence blocked with null metrics and claims_match false. Valid claim discrepancy or truthful mismatch/shortfall needs_information, computed values retained. Ready only symbolic arithmetic agreement. Return output.schema.json. No actual deployment.

![Workflow](workflow.svg)

Canonical input {"P":37,"S":16} → {"q":2,"r":5,"sig":3,"minimal":40,"minimal_blanks":3,"minimal_sheets":10,"fixed":48,"fixed_blanks":11,"fixed_sheets":12}. Alternate {"P":32} → {"q":2,"r":0,"sig":2,"minimal":32,"minimal_blanks":0,"minimal_sheets":8,"fixed":32,"fixed_blanks":0,"fixed_sheets":8}.
