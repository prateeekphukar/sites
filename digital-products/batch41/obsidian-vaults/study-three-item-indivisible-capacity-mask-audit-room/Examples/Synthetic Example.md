# Worked examples
## Three-item indivisible capacity mask
Inputs: `{"m1":20,"m2":15,"m3":10,"p1":8,"p2":6,"p3":6,"cap":25,"position1":1,"position2":2,"position3":3}`

Expected arithmetic: `{"mask":6,"priority":12,"count":2,"minutes":25}`

Boundary: `{"cap":0}` → `{"mask":0,"priority":0,"count":0,"minutes":0}`.

Exactly three unique item identities/evidence positions 1,2,3 weights 1,2,4. Enumerate masks 0..7, sum selected whole minutes and priorities; discard minutes>cap. Lexicographic greatest priority, greatest count, least minutes, lowest mask. Zero mask always valid. Compare mask, priority, count, minutes independent claims. This is audit of explicit priority numbers, not instruction on study choices.

## Two-day FIFO review backlog cohort
Inputs: `{"B":6,"A1":5,"A2":4,"C1":8,"C2":5}`

Expected arithmetic: `{"oldRem":0,"A1Rem":0,"A2Rem":2,"endDay1":3,"endDay2":2,"unused1":0,"unused2":0}`

Boundary: `{"B":1,"A1":1,"A2":6,"C1":5,"C2":2}` → `{"oldRem":0,"A1Rem":0,"A2Rem":4,"endDay1":0,"endDay2":4,"unused1":3,"unused2":0}`.

Require distinct opening, day1, day2 record IDs and evidence. Day1 serve old first, then A1 using C1; endDay1 sum remnants, unused1 remaining capacity. Day2 fresh C2 only, serve old then A1 remnant then A2. Derive oldRem,A1Rem,A2Rem,endDay2 sum,unused2. Capacity unused day1 never carried. Compare seven claims independently; zero legitimate.

[[Home]]
