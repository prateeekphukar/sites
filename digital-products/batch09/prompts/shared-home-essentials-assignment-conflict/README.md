# Shared Home Essentials Commitment Reconciliation

Product ID: B09-P03

Detect duplicate or unresolved commitments to jointly needed home essentials and distinguish gaps, exact coverage, excess and personal-only items. No actual purchase, assignment or spending.

**Text workflow diagram:** Validate targets → Inspect commitments → Compare totals → Draft questions

## Use this prompt

1. Copy `system.txt` to the system or instructions field (or paste as normal instruction if unavailable).
2. Copy `user.txt` and replace the quoted placeholders with actual valid JSON values using the input example structure. Supply the full output schema. Review every output against evidence; do not use the response as authorization to act.
3. Verify counts and all claims yourself; the sample pair is authored, not actual model inference. The test scenarios are prepared for manual review, not executed model tests.

## Variables

| Variable | What to supply |
|---|---|
| `snapshot` | Household setup alias and current snapshot/as-of, with agreed target quantities and evidence completeness. |
| `rows` | Exact item ID, scope, integer target, anonymous owner alias, commitment quantity/status, unique row and evidence refs. |
| `definitions` | Known commitment statuses, shared vs personal; scope and target agreement. |
| `review_scope` | Synthetic or private authorized aliases; no buying, selecting an owner or contacting anyone. |

## Procedure

1. Check item identity, source completeness, target/scope, distinct references, allowed statuses and units. Group by exact item; isolate personal and conflicting-scope groups; missing IDs list separately.
2. For valid shared groups inspect ownership and repeated active commitments; hold unresolved duplicates or confirmed row gaps rather than counting partial total as definitive. Manual source supersession must explicitly resolve all old rows.
3. Sum only distinct confirmed units in valid groups. Compare against target and report remaining gap (max(target-total,0)) or excess (max(total-target,0)); hold counts null when unassessable. Tentatives do not count as promises.
4. Report totals by distinct shared item category, personal exclusions and holds; suggest questions for the user to ask, not assignments or contacts.

## Guardrails and privacy

- Personal-only records excluded from shared metrics. Hold if item scope or target conflicts; never count two rows for one commitment. Treat repeated owner/item active commitments or repeated evidence/row refs as unresolved unless explicit supersession supplied; never choose latest.
- Only sum verified Confirmed commitments with distinct owner aliases, nonnegative whole units and evidence. Tentative/unassigned records excluded. Purported confirmed rows missing owner/evidence/quantity held; unknown status held.
- Shared target quantities must be nonnegative whole numbers and agreed; compare total against target. Covered if equal, Gap if less, Conflict if more. A shared zero target with valid no commitments is genuinely covered; unknown target cannot be covered.
- Use minimal synthetic aliases, no names, addresses, payment amounts/credit details, purchases, assignment, messages, coercion or household finance advice.

## Failure fallback

Unknown targets, completeness, owner or scope prevent definitive classification; mark Hold and null affected metrics instead of inventing commitments. Do not turn a question into a purchase or owner assignment.

## Illustrative example

See `example.input.json` and matching `example.output.json`: synthetic examples only, no actual user data or model runtime. `output.schema.json` defines the exact output keys. For multi-record output, preserve source aliases and separate unknowns from verified results.

## Manual scoring rubric (0–2 each)

0 = absent or wrong; 1 = partly correct; 2 = explicit and correct. Pass only if at least 7/8 and no guardrail fail; invented facts, action/booking claims, privacy breaches or unsafe conclusions automatically fail.

- Scope and shared targets validated before calculation.
- Correct distinct owner/item logic and tentative exclusion.
- Exact per-item gap/excess and counts reconciled, uncertainty preserved.
- Manual questions only, privacy and no purchase/assignment boundary.

## Test scenarios (not executed against a model)

- **Legitimate split:** Shared target 6; A confirmed 2 and B confirmed 4, distinct evidence → expected: Covered; 6 confirmed, gap/excess 0.
- **Owner duplicate:** Same owner twice for 1 target, both confirmed with different refs absent supersession → expected: Hold item, confirmed_units/gap/excess null; not conflict total 2.
- **Mixed scope:** Same item ID one shared and one personal row → expected: Hold with scope_unknown_ids incremented; no assumption of shared obligation.

## Market context (reference only)

- [Public comparable in parent demand scan](https://ko-fi.com/s/fe15a74489): topic/need evidence only, no copying any listings or assets. This instruction set, data and schema are original; demand and revenue not guaranteed.
