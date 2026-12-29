# Grounded Support Policy Routing Review

**Practical use:** A support lead wants a deterministic review aid for sorting generic cases based on a supplied current policy-version roster, and to prevent uncontrolled draft responses when policies conflict or cannot be verified.

![Original workflow](diagram.svg)

```sh
node run.mjs support-policy-escalation support-policy-escalation/sample.json
```

## Input shape

- `rules`: 0–500 records with unique combination of id and version, exact category label and route: draft-response-for-review, escalate-for-review, or hold.
- `activeVersions`: 0–500 explicit {ruleId,version} pins supplied by the user. Policy text, applicability and currentness are not inferred. Conflicting pins and supplied pins with no matching rule version are global hold flags; unknown missing rules may affect any case.
- `cases`: 1–500 unique ID and category pairs. Categories are literal strings, not free-text classifier predictions.

## Output

Only exact category matches on a supplied pinned version can determine a route. Relevant rules that lack a pin, missing applicable rules, contradictory active route declarations, conflicting pins or missing pinned records produce a hold and explicit reason; all applicable rule IDs and versions are listed. A supplied pinned route "hold" remains hold even with no ambiguity. An older rule is not selected merely because it is present; it is excluded by a different valid pin.

Synthetic example: RET v2 says escalate-for-review, older v1 says draft-response-for-review, PACK v3 says draft-response-for-review. Pins v2 and v3 route returns and packing appropriately, and billing holds without an applicable policy. Tests cover contradictions, missing context and version ambiguity.

**Review boundary:** This is a local routing suggestion using only supplied labels, not a generated support response, policy interpretation, automatic dispatch, verified policy source, account action or actual escalation. A policy owner must establish the real current rules and review any action. It differs from feedback conflict resolution because pins are policy-source IDs/versions and rule routes, not client authority decisions.
