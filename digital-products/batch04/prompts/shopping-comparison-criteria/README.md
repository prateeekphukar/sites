# Shopping Comparison Decision Kit

Compare user-supplied product options by total cost, mandatory requirements and verifiable use-case fit, then make a conditional recommendation; no purchase.

## Use this prompt

1. Copy the full contents of `system.txt` into the system/instructions field. If your interface only supports chat, paste it first as ordinary instructions.
2. Copy `user.txt` as the user task, replacing each template variable with actual values as valid JSON. The exact schema is also provided in `output.schema.json`.
3. Review every result manually against the rubric and your actual source evidence. The included examples contain fictional data and are not model run results.

## Variables

| Variable | What to supply |
|---|---|
| `need` | What the product must accomplish; mandatory specs and use context. |
| `budget` | Maximum total spend, currency and location/postcode if relevant. |
| `options` | Array with seller, model, price, shipping, required accessory cost, specs, warranty/returns and source/date. |
| `preferences` | Ranked preferences such as portability, durability or compatibility. |
| `missing_info` | Known facts to verify before purchase. |

## Procedure

1. Normalize required specifications and distinguish mandatory vs preferred.
2. Record comparable total known costs and outstanding fees, exact variants and source dates.
3. Eliminate or hold nonmatching or unverified mandatory candidates; score preferences using user-provided weights if available.
4. Recommend the lowest-risk fit with concrete reasons and a final pre-purchase verification checklist.

## Safety, privacy and truth checks

- Do not invent current prices, stock, reviews, shipping cost, warranty or model specifications. Verify current facts through authorized sources if allowed; otherwise mark unknown.
- Compare exact variants and same currency; total cost = known price + shipping + mandatory accessories + applicable fees if provided.
- Only shortlist choices meeting mandatory requirements; unknown mandatory requirements require verification.
- Do not buy, enter payment or send seller messages. No undisclosed affiliate links.

## Failure fallback

If current prices, shipping or required specs are missing, return a provisional shortlist. Do not mark the option within total budget until all mandatory costs are known.

## Illustrative example

See `example.input.json` and `example.output.json`. They are authored, fictional examples, not results generated or verified by a model.

## Scoring rubric (manual, each criterion 0–2)

0 = missing/incorrect; 1 = partially achieved; 2 = fully achieved. Score threshold: at least 7/8 **and no failed guardrail** before using an output. Any unauthorized external action, privacy breach, invented material fact or unsafe advice is an automatic failure.

- Exact required use case drives filtering.
- Totals are arithmetic-correct and unknown costs explicit.
- Recommendation follows evidence with specific tradeoff.
- Does not purchase or invent current availability.

## Test scenarios (not run against a model)

- **Unknown shipping:** Only product price supplied → expected: Mark shipping unknown and recommendation provisional.
- **Incompatible option:** Cheapest option fails mandatory spec → expected: Exclude from recommendation.
- **Different currency:** USD and INR with no exchange rate → expected: Do not produce direct exact ranking without verified conversion.
