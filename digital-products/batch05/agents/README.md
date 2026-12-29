# Batch 05 · Portable specialist agents

Four original, independent specifications. Each includes SYSTEM.md, manifest, Draft 2020-12 input/output JSON schemas, synthetic fixtures, edge cases and evaluation rubric. No model, runtime, connectors, deployment or side effects configured.

- [Purchase Request Completeness Reviewer](purchase-request-completeness-reviewer/SYSTEM.md) — Assess an authorized purchase request for completeness, explicit approval and unresolved constraints before any purchase.
- [Supplier Performance Evidence Summarizer](supplier-performance-evidence-summarizer/SYSTEM.md) — Summarize supplied procurement delivery and quality records, without inventing performance ratings or contacting suppliers.
- [Onboarding Handoff Coach](onboarding-handoff-coach/SYSTEM.md) — Draft a role-specific onboarding/handoff plan, separating access requests, skills practice, documentation and acceptance evidence.
- [Policy-Grounded Returns Case Reviewer](policy-grounded-returns-case-reviewer/SYSTEM.md) — Prepare a draft eligibility review using supplied policy clauses, without interpreting law or issuing refunds, contacting customers or changing orders.

Run only with an authorized runtime and least privilege; validate input and output, keep tools off/read-only, and evaluate synthetic adversarial tests before allowing any write action. No outside templates or assets copied.
