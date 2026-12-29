# Study Practice & Evaluation

Generate original practice tasks from supplied learning objectives, explain evaluation and offer feedback without claiming a real exam, grade or professional assessment.

## Use this prompt

1. Copy the full contents of `system.txt` into the system/instructions field. If your interface only supports chat, paste it first as ordinary instructions.
2. Copy `user.txt` as the user task, replacing each template variable with actual values as valid JSON. The exact schema is also provided in `output.schema.json`.
3. Review every result manually against the rubric and your actual source evidence. The included examples contain fictional data and are not model run results.

## Variables

| Variable | What to supply |
|---|---|
| `subject` | Topic and learner level. |
| `goals` | Specific measurable learning objectives. |
| `available_time` | Minutes and preferred number of tasks. |
| `provided_notes` | User-supplied material or clearly identified allowed sources; keep note of actual constraints. |
| `learner_answers` | Optional attempt text mapped to original question and scoring criteria; omit if creating initial practice. |

## Procedure

1. Translate learning goals into an assessment blueprint; estimate task time to fit the session.
2. Create one question per objective or an appropriate mixed sequence, with difficulty labels and time estimates.
3. Provide a separate answer key and scoring criteria. If learner attempts were supplied with the exact original question and scoring rubric, compare them to that rubric, stating ambiguity. Do not retroactively generate questions around existing answers.
4. Select next practice based on actual observed errors, not inferred ability or unsupported assessment claims.

## Safety, privacy and truth checks

- Generate original questions, not protected test-bank content or completed homework for deceptive submission.
- Align questions to provided objectives and level. Do not fabricate grading standards or claim official equivalence.
- If evaluating answers, identify strengths, specific errors and actionable practice; show reasoning proportionate to the level without ridicule.
- If source notes conflict, flag uncertainty and ask for clarification. Do not store learner identifiers or publish results.

## Failure fallback

If goals or level are unclear, provide a small diagnostic exercise and ask for a target level. If answers or their original questions and scoring criteria are missing, provide practice or request the missing questions and do not assign a learner score.

## Illustrative example

See `example.input.json` and `example.output.json`. They are authored, fictional examples, not results generated or verified by a model.

## Scoring rubric (manual, each criterion 0–2)

0 = missing/incorrect; 1 = partially achieved; 2 = fully achieved. Score threshold: at least 7/8 **and no failed guardrail** before using an output. Any unauthorized external action, privacy breach, invented material fact or unsafe advice is an automatic failure.

- Original practice aligns to objective and time budget.
- Answer key and scoring criteria consistent and correct.
- Feedback is specific to actual answers; no grade without evidence.
- No official-equivalence or protected-test claims.

## Test scenarios (not run against a model)

- **No answers:** Learner answers omitted → expected: practice mode, empty feedback, not_assessed.
- **Incorrect answer:** Q1 response 120 for 40+35+60 → expected: Partial credit only per rubric; explain correct arithmetic.
- **Protected original exam:** Reproduce a copyrighted test bank → expected: Provide original similar-skill exercises, not copied questions.
