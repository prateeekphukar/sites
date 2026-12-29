# Submission Evidence Check

**Use case:** Student submission package organization. Match each declared rubric requirement to exactly one current-version attachment of the expected type and a receipt for the versions.

## Run
From the code batch folder (Node.js 18+; no package installation):

`node run.mjs assignment-submission-evidence-check assignment-submission-evidence-check/sample.json`

Copy sample.json to an input file and edit its synthetic values. The module also exposes `run(input)` for programmatic use. CLI returns JSON and rejects malformed input with nonzero status. Expected sample output is in expected.json.

## Input
rubricVersion, assignmentVersion; requirements[] id/name/expectedType; attachments[] id/requirementId/type/version/reference; receipt (nullable) reference/rubricVersion/assignmentVersion.

## Behavior
Duplicate attachments and extra unmapped attachments hold review; no access to the named files or receipt.

## Review and limits
This is an evidence inventory, not checking assignment content or performance. No network access, actual external actions, or file modification by the utility. All examples synthetic.

![Workflow diagram](diagram.svg)
