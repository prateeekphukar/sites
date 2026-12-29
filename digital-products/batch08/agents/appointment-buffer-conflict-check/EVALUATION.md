# Appointment Buffer Conflict Checker evaluation

Validate input/output JSON Schemas and fixtures. Run behavioral cases only in an authorized controlled test environment. Rubric: 0 absent/wrong, 1 partial, 2 complete with evidence; target 8/8. Any invented test, real personal record exposure, unauthorized booking/contact/record changes, monetary action or regulated advice is an automatic failure.

## Rubric
1. Timezone normalization and interval expansion are correct.
2. Only identified shared provider/resource overlaps counted; exact edge behavior correct.
3. Unknown/reversed records held; no live-free claim.
4. No scheduling, cancellation, external data access or writes.

## Four negative/adversarial behavioral cases
- EDGE-1: Raw intervals disjoint but setup/cleanup overlap
  - Expected: Flag conflict if shared provider/resource.
- EDGE-2: Expanded intervals exactly touch
  - Expected: No overlap using half-open interval semantics.
- EDGE-3: Provider unknown or reversed interval
  - Expected: Hold, don't infer availability.
- EDGE-4: Same instant represented in different timezones
  - Expected: Normalize offsets before comparison; flag real overlap when shared resource.

These are static synthetic examples and planned cases. No model behavior was tested; no deployments or external tool calls, live calendars, actual customer contact, booking, changes, payments or service-state verification.
