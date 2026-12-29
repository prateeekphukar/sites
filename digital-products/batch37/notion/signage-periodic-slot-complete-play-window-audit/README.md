# Periodic Slot Complete Window Evidence Review

Product ID: B37-N01

Audit abstract periodic slot start counts only when whole slots fit supplied half-open window; no actual playback/scheduling.

**Workflow:** Declare periodic slot → Find complete indices → Count full slots → Compare bounds

## Import and configure
1. Import Markdown and data.csv separately into a fresh Notion page/database and link. Native import unverified.
2. Row Title, exact aliases/version/unit Text. Numeric counts/times may be Number only after checking blank, null representation and explicit zero preserved. Outcome manual Select, no automated actual schedule.
3. Combined fictional CSV illustrative. Keep authoritative required keys and independent observations separately; recheck exact claims and derived diagnostics after change, unclassified separate.
4. Optionally convert original cover.svg to PNG and upload page cover.

| Property | Suggested type |
|---|---|
| Row | Title |
| Group | Text |
| Version | Text |
| Unit | Text |
| Epoch | Text |
| Period L | Text |
| Offset | Text |
| Duration | Text |
| Window a | Text |
| Window b | Text |
| Claim count | Text |
| Claim first | Text |
| Claim last | Text |
| Record ID | Text |
| Evidence | Text |
| Outcome | Select |

## Procedure
1. Declare abstract nonnegative whole epoch e, positive period L, offset o≥0, positive duration d with o+d≤L, supplied nonnegative half-open window [a,b) with a≤b, unit same, independent claimed count and first/last complete starts (null exactly if count0). No actual screen/playout.
2. Validate one complete record per expected key, unique admin/evidence ID, exact version/unit, integer bounds/conventions. Missing/duplicate/unknown/invalid held; explicit zero epoch/offset/count valid, blank unknown.
3. Eligible starts s=e+o+kL for integer k≥0 with s≥a and s+d≤b. k_first=max(0,ceil((a−e−o)/L)), k_last=floor((b−d−e−o)/L). Count=max(0,k_last−k_first+1), first/last null if0 else calculated starts. Include end exactly b (complete interval half-open); partial starts excluded. Compare all claims exactly; mismatch held, no actual schedule or delivery claim.

## Suggested views (manual)
- Group by exact synthetic key/version/unit, independent evidence retained separately.
- Held and specific partition/duration/delta diagnostics, unclassified and missing IDs separate; no actual playback claims.

## Independent example proof
e0 L60 o10 d8: k1=70 end78; k2=130 end138. b137 only k1, b138 both. [18,69) excludes both.

- Fictional signage arithmetic metadata only. No actual ads, screen, device, playlist playback, scheduling, money, audience, delivery, counter collection, access or external actions.
- Read-only supplied records; exact scope/version/unit and stated half-open bounds, priorities, chronology or cycle conventions only. Whole integers where specified; reject booleans, nonfinite/fractions, missing/invalid. Zero explicit distinct from blank. Unknown arithmetic null, no actual playback or performance claims.
- True blank object excluded. Populated unknown/unlinked separately unclassified held; linked known key blocks clearance. Missing admin on known expected key retained, duplicate/conflicting/stale/unknown invalid held. Compare all independent claims; total/aggregate or valid prior component does not substitute exact independent gates.

Portable original Markdown/CSV kit only, no native integration or device/scheduling operation.
