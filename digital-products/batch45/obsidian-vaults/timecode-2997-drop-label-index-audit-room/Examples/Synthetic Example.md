# Worked examples
## 29.97 drop-label index
Canonical {"h":0,"m":10,"s":0,"f":0,"nominal":30,"rate_N":30000,"rate_D":1001,"mode":"DF"} → {"nominal_index":18000,"skip":18,"index":17982}.

Alternate {"m":1,"f":2} → {"nominal_index":1802,"skip":2,"index":1800}.

Explicit nominal 30, rational 30000/1001 DF. T=60h+m; N=(3600h+60m+s)*30+f; skip=2*(T-floor(T/10)); index=N-skip. Reject s=0 and m%10!=0 and f<2 (omitted label). Compare all three claims; no real media timing manipulation.

## 24h single rollover duration
Canonical {"start":2073599,"end":1,"wrap":true,"nominal":24,"mode":"NDF"} → {"normalized_end":2073601,"exclusive":2,"inclusive":3}.

Alternate {"start":0,"end":0,"wrap":false} → {"normalized_end":0,"exclusive":0,"inclusive":1}.

Day index bound 24*3600*24−1=2073599. Require wrap true exactly when end<start, false otherwise. normalized_end=end+2073600 if wrap else end; exclusive=normalized_end-start; inclusive=exclusive+1. No automatic rollover assumption or actual media action.

[[Home]]
