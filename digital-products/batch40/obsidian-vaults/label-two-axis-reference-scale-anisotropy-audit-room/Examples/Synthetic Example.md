# Worked examples
## Two-axis reference anisotropy
Input fields: `{"tx":100,"ty":100,"mx":99,"my":101,"t":200}`

Expected recorded calculation: `{"xb":9900,"yb":10100,"cross":200,"denom":10000,"within":true}`

Counterexample: `{"tx":100,"ty":100,"mx":99,"my":101,"t":199}` → `{"xb":9900,"yb":10100,"cross":200,"denom":10000,"within":false}`.

Require distinct horizontal/vertical reference identities and evidence and positive target/observed spans. xb=floor(10000*mx/tx), yb=floor(10000*my/ty). Cross=abs(mx*ty-my*tx), denom=tx*ty. within=(cross*10000<=t*denom). Compare each signed-independent claimed metric, including boolean; don't compare floored ratios for threshold. Even accurate claims outside tolerance are held; no calibration or corrective settings.

## Two-anchor translation consistency
Input fields: `{"W":100,"H":100,"ax":10,"ay":10,"aox":15,"aoy":13,"bx":80,"by":50,"box":84,"boy":54,"t":1}`

Expected recorded calculation: `{"dxA":5,"dyA":3,"dxB":4,"dyB":4,"maxDifference":1,"within":true}`

Counterexample: `{"W":100,"H":100,"ax":10,"ay":10,"aox":15,"aoy":13,"bx":80,"by":50,"box":84,"boy":54,"t":0}` → `{"dxA":5,"dyA":3,"dxB":4,"dyB":4,"maxDifference":1,"within":false}`.

Two distinct anchors and evidence; source pair and observed pair each distinct, all coordinates inclusive in W,H. dxA=aox-ax, dyA=aoy-ay, dxB=box-bx, dyB=boy-by. maxDifference=max(abs(dxA-dxB),abs(dyA-dyB)); within=maxDifference<=t. Compare six claims, preserve signed values. Accurate outside tolerance is held. No movement/settings recommendation.

[[Home]]
