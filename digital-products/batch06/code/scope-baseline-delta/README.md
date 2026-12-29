# Scope Baseline Delta

**Practical use:** A freelancer preparing a change-request discussion compares a versioned scope snapshot with a proposed version, and wants specific differences instead of treating broad words like "approved" as sufficient.

![Original workflow](diagram.svg)

```sh
node run.mjs scope-baseline-delta scope-baseline-delta/sample.json
```

## Input shape

- `baseline` and `proposed`: objects with explicit nonblank version labels (max 80 chars) and arrays of up to 500 items each.
- Each item: unique case-sensitive nonblank ID (max 80 chars), title (max 200), quantity (whole 0–1,000,000), unit (max 50) and deliverable (max 1,000). Text fields are trimmed; case and content otherwise preserved. Arrays may be empty for all-addition/all-removal comparisons.
- IDs must remain stable across versions if the item is substantively the same item. The tool does not infer identity by title or guess equivalence.

## Output

Compare item IDs, record added and removed items, exact before/after values for modified fields and unchanged IDs. Quantity delta is computed only when units match exactly; a unit change produces null, without converting units. A version reused while any listed content changed gives `hold-reused-version`. A new version without a listed change produces `no-listed-content-delta`; it is not a verified version release.

Synthetic example: v1 has A landing page (1 page) and B editable copy. v2 has A revised to 2 pages and a new C QA note. A quantity delta +1; B removed; C added. Three changed IDs. No cost, timeline or financial assumption is inferred.

**Review boundary:** This is a local difference report, not a contract interpretation, scope amendment, quote, legal decision or acceptance. Use the listed differences to prepare a discussion and verify the real files/authorized decisions separately. Does not duplicate the earlier reference-presence checklist; it detects version-specific scope change.
