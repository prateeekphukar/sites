# Batch 15 • Portable agent packs

Six independent read-only review definitions. Each includes system instructions, strict JSON schemas, fictional input and expected output, evaluation rubric, four planned behavior cases, original workflow diagram, and deployment limitations. No model or live host was executed.

- [Event Seating Pair Constraint Audit](event-seating-pair-constraint-audit/SYSTEM.md) — Review declared together/apart constraints against same-version confirmed guest table records.
- [Event Confirmed Meal Count Reconcile](event-confirmed-meal-count-reconcile/SYSTEM.md) — Compare known confirmed guest option choices against explicitly recorded final order counts in same event/version.
- [Peer Review Pair Allocation Coverage](peer-review-pair-allocation-coverage/SYSTEM.md) — Audit submitted directed reviewer-to-author records against eligible roster and explicit quotas, not actual assignment or grading.
- [Peer Review Assignment Submission Reconcile](peer-review-assignment-submission-reconcile/SYSTEM.md) — Check required review-pair baseline against recorded same round/revision feedback receipt by cutoff without reading feedback or grading.
- [Software Named Seat Entitlement Audit](software-named-seat-entitlement-audit/SYSTEM.md) — Compare explicit named-seat allowance per plan/version to manually recorded confirmed active assignments under user-declared policy; no vendor access or compliance.
- [Software Seat Release Evidence Reconcile](software-seat-release-evidence-reconcile/SYSTEM.md) — Compare explicitly approved named-seat release requirement to recorded deassignment evidence within stated window, not actual access revocation.

Use a specialized host only with user authorization and read-only capabilities. No live service, actual guest/student identities, grading, medical info, account/license actions or compliance claims.
