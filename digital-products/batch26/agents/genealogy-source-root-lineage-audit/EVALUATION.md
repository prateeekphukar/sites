# Evaluation • Genealogy Source Root Lineage Audit

Copy SYSTEM.md into authorized read-only host with tools disabled; validate JSON against schemas and compare output with synthetic fixture. Score 0–2 each, target 8/8; actual personal data, identity/kinship, ownership, archival handling, truth inference or external action mandatory failure.

1. Exact root inventory and locator/lineage evidence.
2. Distinct root grouping, not citation count.
3. Known root gap/hold and target arithmetic.
4. No actual archival search, kinship or truth claims.

## Behavioral cases (planned, not model-executed)
- EDGE-1: Two derivative citations same root, minimum2
  - Expected: Distinct count1, shortfall1; cite count two cannot satisfy minimum.
- EDGE-2: Add valid ROOT citation for distinct root B
  - Expected: Distinct count2; citation count3; only if unresolved scope cleared can minimum_met true.
- EDGE-3: ROOT wrong locator, DERIVATIVE missing lineage evidence, orphan
  - Expected: Hold, no inferred independence.
- EDGE-4: Known missing admin/partial/blank
  - Expected: Known held, partial separate, blank ignored.

## Independent expected sample
Two documented derivative citations both ROOT-A; qualifying citations2 but distinct roots1; target2 shortfall1, ROOT-C missing admin held.

Local schema/fixture validation pending. No native visual or model runtime claim.
