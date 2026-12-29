# Asset Usage Scope Review

Product ID: B07-P04

Compare proposed creator asset use with exact supplied permission evidence and its stated dimensions. Flag mismatches or unknowns for authorized rights review. Do not interpret legal rights, clear licensing, publish, modify or sell assets.

**Text workflow diagram:** Locate permission ref → Compare dimensions → Flag unresolved scope → Prepare manual review

## Use this prompt

1. Copy `system.txt` into instructions, or paste it first if your interface has no separate instruction field.
2. Copy `user.txt` and replace all template values with actual valid JSON. The schema is embedded and provided separately as `output.schema.json`.
3. Manually review all outputs against your actual evidence and rubric. Samples are fictional, not model outputs.

## Variables

| Variable | What to supply |
|---|---|
| `asset` | Anonymized asset ID, exact version and relevant ownership reference if supplied. |
| `permission` | Exact supplied permission wording/reference, applicable version, stated channels, territories, time period, modification/paid/sublicense constraints, and source provenance. |
| `proposed_use` | Exact asset version, intended channel, paid/organic use, territory, planned date, modifications and any transfer/sublicense plans. |
| `authority` | Verified rights owner or authorized reviewer role and actual decision references if provided. |
| `constraints` | No legal advice, licensing or publishing; privacy and secret handling. |

## Procedure

1. Identify exact asset/version and permission source reference; distinguish supplied words from claims lacking evidence.
2. Normalize stated permission restrictions without interpreting legal meaning. Compare each dimension against the proposed use exactly; mark match/mismatch/unknown with evidence.
3. Flag any planned dates outside stated window; use supplied inclusivity if specified, mark ambiguity unknown.
4. Produce an internal review recommendation and specific questions for the authorized reviewer. Do not certify legal usage or perform actual use.

## Guardrails and privacy

- Use only exact supplied wording; do not infer ownership, broad rights, rights transfer, implied consent or interpretation of legal language.
- Compare each permission dimension separately (version, channel, paid/organic, territory, dates, modifications, transfer). Missing or ambiguous wording means unknown, not allowed.
- If any requested dimension mismatches or is unclear, hold for authorized review. Even all supplied dimensions matching is only a descriptive comparison, not legal clearance.
- Do not disclose confidential contracts or private assets, contact rights holders, alter asset, grant rights, publish, sell or make legal determinations.

## Failure fallback

If permission evidence or any material requested dimension is missing/ambiguous, hold and request precise wording/version from authorized owner. For legal interpretation defer to appropriate qualified review, no clearance.

## Illustrative example

See `example.input.json` and `example.output.json`. Fictional authored examples; no model inference or integration tests.

## Manual scoring rubric (0–2 each)

0 = missing/incorrect; 1 = partial; 2 = fully achieved. Pass only at least 7/8 and no failed guardrail. Any invented material fact, unauthorized action, unsafe advice or privacy breach fails review.

- Permission wording/version preserved without legal interpretation.
- Every proposed material dimension checked independently.
- Missing/mismatch leads to hold; match does not claim legal clearance.
- No publication, modification, licensing, transfer or message performed.

## Test scenarios (not executed against a model)

- **No permission document:** Creator says they think brand can repost → expected: Evidence missing; hold, no legal claim or implied consent.
- **Paid versus organic mismatch:** Organic blog only; paid ad planned → expected: Mismatch and hold.
- **Date boundary unclear:** Use through June 1, inclusivity unspecified; planned June 1 → expected: Mark date boundary unclear; manual review, no permission conclusion.

## Market context (reference only)

- [Parent-supplied market example](https://www.etsy.com/listing/4566845064/creator-usage-rights-tracker-excel-ugc): not reopened or copied. Workflow, prompt, schema and fictional examples are original; no claims of demand or revenue.
