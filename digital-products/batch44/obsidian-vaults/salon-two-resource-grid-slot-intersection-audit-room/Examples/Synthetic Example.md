# Worked examples
## Two-resource grid slot intersection
Canonical `{"staff0":10,"staff1":90,"station0":25,"station1":100,"D":30,"g":15,"o":0}` → `{"lo":25,"hi":90,"count":3,"earliest":30,"latest":60}`.

Alternate `{"D":70}` → `{"lo":25,"hi":90,"count":0,"earliest":null,"latest":null}`.

Require 0<=staff0<staff1 and 0<=station0<station1. lo=max starts, hi=min ends; enumerate grid starts o+k*g for integer k>=0 with unrestricted nonnegative origin o, start>=lo and start+D<=hi. Count and earliest/latest (null if none). Grid candidates not actual availability; compare independent claims. Zero grid invalid.

## Three-request distinct station matching
Canonical `{"requestA":"A","requestB":"B","requestC":"C","stationX":"X","stationY":"Y","stationZ":"Z","AX":1,"AY":1,"AZ":0,"BX":0,"BY":1,"BZ":1,"CX":1,"CY":0,"CZ":1,"claimA":"X","claimB":"Y","claimC":"Z"}` → `{"count":2,"permutations":[ ["X","Y","Z"],["Y","Z","X"]],"first":["X","Y","Z"],"eligible":true}`.

Alternate `{"claimA":"Y","claimB":"X","claimC":"Z"}` → `{"count":2,"permutations":[ ["X","Y","Z"],["Y","Z","X"]],"first":["X","Y","Z"],"eligible":false}`.

Require distinct request and station aliases, all six independent identities/evidence and each binary eligibility row explicit. Enumerate all six permutations of the three station aliases. Retain exactly those with eligibility=1 for each corresponding request. Order by declared station X/Y/Z indices, not alias spelling; first=null if no match. Independent claimed assignment must contain all distinct declared stations; eligible only if present among feasible permutations. Do not infer real appointment allocation.

[[Home]]
