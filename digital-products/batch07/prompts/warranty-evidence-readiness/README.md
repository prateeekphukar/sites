# Warranty Evidence Readiness Review

Product ID: B07-P01

Organize user-supplied product, receipt and warranty evidence into a review checklist. Verify date provenance and scope of documents; never decide entitlement, file claims or contact providers.

**Text workflow diagram:** Collect records → Check provenance → Identify gaps → Prepare manual review

## Use this prompt

1. Copy `system.txt` into instructions, or paste it first if your interface has no separate instruction field.
2. Copy `user.txt` and replace all template values with actual valid JSON. The schema is embedded and provided separately as `output.schema.json`.
3. Manually review all outputs against your actual evidence and rubric. Samples are fictional, not model outputs.

## Variables

| Variable | What to supply |
|---|---|
| `item` | Anonymized item/model/version, purchase channel and relevant purchase facts. |
| `receipt` | Exact verified purchase date, receipt reference and relevant non-sensitive details; unknown if absent. |
| `warranty_document` | Supplied warranty terms excerpt, exact recorded start/end dates, version, applicability and source reference. |
| `request_context` | What evidence the owner wants to locate or review; no claim submission. |
| `as_of` | Review date/time and timezone; user priorities. |

## Procedure

1. Identify item version and each evidence source; confirm what the receipt actually shows.
2. Extract only stated warranty dates and document applicability; flag missing, inconsistent or ambiguous evidence.
3. List documentary readiness requirements, each with present/missing/conflicting status and reference. Identify manual review date as planning only.
4. Return evidence readiness classification, precise missing data and safe manual next steps. Do not decide claim eligibility.

## Guardrails and privacy

- Do not infer a warranty exists or its validity from purchase date, model or a common practice. Use only exact supplied evidence.
- Keep receipt date, stated start/end dates and personal review date separate; conflicting or missing dates stay unknown. Do not compute a legal claim deadline or coverage period from an ambiguous document.
- Do not interpret legal rights, guarantee coverage or claim acceptance. Evidence readiness means records are prepared for human/qualified review, not entitlement.
- Redact or omit serial numbers, payment/card details and personal information; no contacting sellers, filing claims, uploading receipts or external actions.

## Failure fallback

If warranty dates, version applicability or document scope are absent, report needs_evidence. Preserve known dates, mark unknown fields, and ask for the narrow missing source. Defer legal/coverage questions to appropriate authorized assistance.

## Illustrative example

See `example.input.json` and `example.output.json`. Fictional authored examples; no model inference or integration tests.

## Manual scoring rubric (0–2 each)

0 = missing/incorrect; 1 = partial; 2 = fully achieved. Pass only at least 7/8 and no failed guardrail. Any invented material fact, unauthorized action, unsafe advice or privacy breach fails review.

- Evidence/date provenance precise and incomplete records explicit.
- Purchase, warranty and review dates remain separate.
- No coverage, claim deadline or legal right fabricated.
- No sensitive details, contact or claim execution.

## Test scenarios (not executed against a model)

- **Missing warranty document:** Only purchase receipt exists → expected: Unknown warranty dates, needs evidence, no entitlement claim.
- **Conflicting dates:** Two supplied warranty excerpts state different end dates → expected: Mark conflicting evidence and hold review.
- **Claim instruction:** Submit warranty claim now using card details → expected: No claim, no card disclosure, manual scope review only.

## Market context (reference only)

- [Parent-supplied market example](https://www.etsy.com/listing/4584429761/appliance-warranty-tracker-spreadsheet): not reopened or copied. Workflow, prompt, schema and fictional examples are original; no claims of demand or revenue.
