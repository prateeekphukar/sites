---
template_id: "incident-postmortem"
category: "incident-learning"
year: 2027
status: draft
review_date:
tags:
  - template/2027
  - template/incident-learning
---

# Incident Postmortem

> [!warning] Use a blameless record and distinguish facts, hypotheses and corrections.
> Keep customer information, private logs and credentials out of shared notes.

**Flow:** ⚠ Detect → 🛟 Mitigate → 🔍 Understand → 🧱 Prevent

## Summary
- Incident reference:
- Affected service / process:
- Discovery date and time (with timezone):
- Recovery date and time (with timezone):
- Reporter / facilitator:
- Known impact:
- Unknown impact:

## Timeline
| Date / time + timezone | Observed event | Evidence location | Action taken |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |

## Contributing conditions
| Condition observed | Evidence | Hypothesis / confirmed cause | Confidence |
|---|---|---|---|
|  |  |  |  |

## Response learning
- What helped detection?
- What slowed recovery?
- Where did a safeguard fail or succeed?
- What did we verify before declaring recovery?

## Prevention actions
| Action | Owner | Due date | Verification method | Status |
|---|---|---|---|---|
|  |  |  |  |  |

> [!example] Fictional incident
> A demo form displayed a success notice even though the mock endpoint returned an error. Evidence: a recorded test returning HTTP 500. Mitigation: remove the false notice. Test: verify success only after an accepted response, and verify retry/error behavior. No customer impact inferred.

## Review
- [ ] Distinguish verified facts from open questions.
- [ ] Confirm owners accept their actions.
- [ ] Schedule a verification review.
