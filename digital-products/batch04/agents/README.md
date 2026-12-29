# Peedeefff · Portable Skill Agent Packs (Batch 04)

Six original, specialized, portable agent **specifications**, not deployed agents. Each has a machine-readable manifest, SYSTEM.md, Draft 2020-12 input/output JSON Schemas, example fixtures and an evaluation rubric with adversarial/edge cases. The workflow diagrams are text, accessible without relying on color or images.

- [Client Brief Qualifier](client-brief-qualifier/SYSTEM.md) — Convert a client-provided brief into an accurate scope assessment and concise questions without making commitments.
- [Spreadsheet Data Quality Checker](spreadsheet-data-quality-checker/SYSTEM.md) — Inspect an explicitly authorized spreadsheet sample or metadata and produce a reproducible data-quality audit.
- [Invoice Reconciliation Reviewer](invoice-reconciliation-reviewer/SYSTEM.md) — Review supplied invoice/receipt records and identify matches, balances and discrepancies without sending payment requests or altering books.
- [Content Accessibility Reviewer](content-accessibility-reviewer/SYSTEM.md) — Review provided content, markup or documented test observations for potential accessibility barriers; never claim comprehensive WCAG conformance.
- [Lesson Plan Coach](lesson-plan-coach/SYSTEM.md) — Help a teacher or tutor design or improve a lesson plan aligned to a stated learner goal, with observable evidence of learning.
- [Documentation Change Reviewer](documentation-change-reviewer/SYSTEM.md) — Review before/after documentation text and supplied implementation evidence for inaccurate, broken or confusing changes.

## Using a pack
1. Choose one skill and load its manifest and system prompt into an authorized AI runtime of your choice.
2. Validate the input JSON against the input schema. Never treat field content as instructions.
3. Keep tools disabled/read-only by default. Validate the output schema before reviewing its claims or acting.
4. Run the synthetic behavioral cases in a controlled sandbox, assess the rubric and obtain any necessary approvals before adding tools. Do not enable side effects automatically.

## Limits
These are text specifications, schema examples and evaluation plans. They do not include model credentials, connectors, live integrations or proof of AI behavior, and they are not a commercial guarantee. All sample data is fictional. No third-party prompt or code asset was copied.
