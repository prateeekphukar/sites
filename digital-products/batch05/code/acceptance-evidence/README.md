# Acceptance Checklist Evidence Screen

**Practical use:** A freelancer or service team receives a handoff checklist and wants to catch missing evidence references before separately reviewing and approving work.

![Illustration](diagram.svg)

```sh
node run.mjs acceptance-evidence acceptance-evidence/sample.json
```

## Input

- `items`: 1–200 check records. Each item requires unique nonblank `id` (up to 64 characters, trimmed and case-sensitive), `title` (up to 250 characters), `required` boolean, and status exactly pending, pass, fail or waived.
- `evidence`: optional list of 0–50 nonblank reference strings, each ≤500 characters. Reference strings are only counted (trimmed duplicates count once); no URL/path is opened. Use private copies and avoid actual sensitive references in shared examples.
- Required status waived is treated as unresolved: it never counts toward declaration support.

## Output and checks

Every passing item needs at least one nonblank evidence reference to count as a supported declaration. The script reports declared statuses and review IDs, required item totals, and whether at least one required item exists and all required items have declared pass plus evidence reference. Optional unresolved checks remain visible even when all required items are supported. This is a completeness screen, not actual acceptance. The sample has two required checks, one supported; REQ-02 is declared pass but lacks a reference, and the optional walkthrough is pending. All remain unapproved by the software. Only count references; raw reference strings are not echoed (titles/IDs are echoed).

**Limitations:** Does not inspect or verify evidence, validate authenticity or meaning, decide quality, waive a requirement, certify compliance, approve a deliverable or send notifications. Separate authorized human review and verification are required. A false declaration with a dummy reference can satisfy this narrow metadata check, so never substitute it for review.
