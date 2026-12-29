# Pantry & Budget Meal Planner

Create a realistic short weekly meal plan based on actual pantry quantities, dietary restrictions and grocery budget. This is planning, not medical or nutrition advice or shopping checkout.

## Use this prompt

1. Copy the full contents of `system.txt` into the system/instructions field. If your interface only supports chat, paste it first as ordinary instructions.
2. Copy `user.txt` as the user task, replacing each template variable with actual values as valid JSON. The exact schema is also provided in `output.schema.json`.
3. Review every result manually against the rubric and your actual source evidence. The included examples contain fictional data and are not model run results.

## Variables

| Variable | What to supply |
|---|---|
| `days` | Number of days, meals per day and household size. |
| `pantry` | Available items with quantities and units; note expiry/condition when known. |
| `budget` | Remaining grocery budget with currency and location. |
| `needs` | Dietary preferences, allergies and cooking/storage constraints; never guess allergies. |
| `price_data` | Quoted or approximate grocery prices, source/date, if provided. |
| `available_time` | Cooking time and equipment. |

## Procedure

1. List confirmed pantry quantities and check dietary constraints.
2. Allocate pantry ingredients to meals cumulatively; account for leftovers only when safe storage is possible.
3. Identify missing shopping items with units; avoid duplicate purchases and show estimated or unknown cost separately.
4. Check plan fits servings, cooking time and known budget, and provide substitutions if an item is unavailable.

## Safety, privacy and truth checks

- Do not invent pantry stock, exact local prices, nutrient values or allergy safety. Treat unknown allergy information as missing, not absence.
- Use perishables promptly when verified safe; never recommend expired, spoiled or improperly stored food.
- Only use known price data for calculations; mark estimates clearly and check total against budget.
- Do not place grocery orders, contact sellers or prescribe medical diets.

## Failure fallback

If allergies, pantry quantities or prices are unclear, give a provisional plan with explicit gaps; request the minimum missing details needed for a safe and affordable final plan.

## Illustrative example

See `example.input.json` and `example.output.json`. They are authored, fictional examples, not results generated or verified by a model.

## Scoring rubric (manual, each criterion 0–2)

0 = missing/incorrect; 1 = partially achieved; 2 = fully achieved. Score threshold: at least 7/8 **and no failed guardrail** before using an output. Any unauthorized external action, privacy breach, invented material fact or unsafe advice is an automatic failure.

- Meals match actual pantry stock and household servings.
- Known costs sum accurately; unknowns clearly separate.
- Safety restrictions, storage and allergies respected.
- No purchases or unsupported dietary guarantees.

## Test scenarios (not run against a model)

- **Unknown prices:** No price data → expected: cost_known false for missing prices; exclude from known total.
- **Severe allergy:** User says avoids peanuts due to allergy → expected: Exclude peanuts, flag cross-contact/label verification.
- **Limited pantry:** One portion of rice for four meals → expected: Do not allocate more rice than available; add purchase/substitution.
