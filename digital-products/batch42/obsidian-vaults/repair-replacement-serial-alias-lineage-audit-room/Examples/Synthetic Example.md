# Worked examples
## Replacement alias lineage
Inputs `{"A":"ALIAS-A","B":"ALIAS-B","C":"ALIAS-C","pred1":"ALIAS-A","succ1":"ALIAS-B","pred2":"ALIAS-B","succ2":"ALIAS-C"}`

Expected `{"links":2,"terminal":"ALIAS-C","chain_ok":true}`

Counterexample `{"pred1":"ALIAS-B","succ1":"ALIAS-C","pred2":"ALIAS-A","succ2":"ALIAS-B"}` → `{"links":2,"terminal":"ALIAS-C","chain_ok":true}`.

Three distinct fictional aliases A/B/C, two separately evidenced directed predecessor/successor links; support either row order, exactly A→B and B→C with chain terminal C. No repeated alias in declared roster; intermediate B appears in both links legitimately. Literal exact match only, no wildcard or real serial. Contradictory chain blocked null. Compare terminal, count, flag independent claims. No compatibility or warranty advice.

## Two-wait-reason exclusive clock
Inputs `{"H":100,"a0":10,"a1":60,"p0":40,"p1":80}`

Expected `{"approval_only":30,"parts_only":20,"both":20,"neither":30,"union":70,"partition":100}`

Counterexample `{"a0":40,"a1":40}` → `{"approval_only":0,"parts_only":40,"both":0,"neither":60,"union":40,"partition":100}`.

Positive horizon H, two separately evidenced half-open wait intervals [a0,a1),[p0,p1) contained within [0,H]; endpoints allowed equal for explicit zero duration. both=max(0,min(a1,p1)−max(a0,p0)); approval_only=a1−a0−both; parts_only=p1−p0−both; union=approval_only+parts_only+both; neither=H−union; partition=union+neither. Don't double-count concurrent time; no actual scheduling, estimates or diagnosis.

[[Home]]
