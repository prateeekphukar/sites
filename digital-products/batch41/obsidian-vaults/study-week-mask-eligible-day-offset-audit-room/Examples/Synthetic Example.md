# Worked examples
## Week mask eligible day offset
Inputs: `{"D":4,"K":3,"f0":1,"f1":1,"f2":1,"f3":1,"f4":1,"f5":0,"f6":0}`

Expected arithmetic: `{"m":5,"q":0,"r":3,"elapsed":5,"due":9}`

Boundary: `{"K":8}` → `{"m":5,"q":1,"r":3,"elapsed":12,"due":16}`.

Seven ordered explicit binary flags indexed 0..6; m=sum positive. Count strictly after D (never count D itself). q=floor((K-1)/m),r=(K-1)%m+1; h=rth allowed offset 1..7 where mask[(D+offset)%7]=1; elapsed=7q+h,due=D+elapsed. Compare five claims independently. No actual date or availability inference.

## Six-position topic run transition
Inputs: `{"bound":2,"position1":1,"position2":2,"position3":3,"position4":4,"position5":5,"position6":6}`

Expected arithmetic: `{"countA":3,"countB":3,"transitions":3,"longest":2,"within":true}`

Boundary: `{"bound":1}` → `{"countA":3,"countB":3,"transitions":3,"longest":2,"within":false}`.

Require six distinct item IDs and evidence, explicit positions 1..6, two distinct role aliases role_a and role_b; each topic1..6 must exactly match one role. Count A/B; transitions number of adjacent unequal pairs; longest contiguous equal-role run; within=longest<=bound. Accurate false held. No interpretation of actual topics or recommendations.

[[Home]]
