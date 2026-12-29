# Worked examples
## Fixed versus minimal signature padding
Canonical {"P":37,"S":16} → {"q":2,"r":5,"sig":3,"minimal":40,"minimal_blanks":3,"minimal_sheets":10,"fixed":48,"fixed_blanks":11,"fixed_sheets":12}.

Alternate {"P":32} → {"q":2,"r":0,"sig":2,"minimal":32,"minimal_blanks":0,"minimal_sheets":8,"fixed":32,"fixed_blanks":0,"fixed_sheets":8}.

Require P>0, S integer multiple of 4 in 4..64. q=P//S,r=P%S,sig=q+(r>0). Minimal tail=ceil(r/4)*4; fixed tail=S if r>0 else 0. Minimal=q*S+minimal tail; fixed=q*S+fixed tail; each blanks=total−P, sheets=total/4. Compare nine independent claims. No printer instructions.

## Three-signature complete-set yield
Canonical {"T":5,"t1":7,"t2":5,"t3":5,"h1":1,"h2":1,"h3":0} → {"u1":6,"u2":4,"u3":5,"complete":4,"short":1,"left1":2,"left2":0,"left3":1,"def1":0,"def2":1,"def3":0}.

Alternate {"T":4} → {"u1":6,"u2":4,"u3":5,"complete":4,"short":0,"left1":2,"left2":0,"left3":1,"def1":0,"def2":0,"def3":0}.

For each distinct signature, held<=total. usable=total−held; complete=min(usable1,usable2,usable3); short=max(0,T−complete); leftovers=usable−complete; per-type deficits=max(0,T−usable). All explicit integers incl zero. Truthful shortfall held, no production advice.

[[Home]]
