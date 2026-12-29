# Peer Review Pair Allocation Coverage

Product ID: B15-N03

Audit explicit pseudonymous review-pair evidence with incoming/outgoing quotas, never assign actual students.

**Workflow:** Set quotas → Check directed pairs → Count valid slots → Review holds

## Import and configure

1. Create a fresh Notion page and import this Markdown page; separately import `data.csv` as a database. Link the imported database to this page. Native Notion import has not been tested.
2. Set the property types below. Exact IDs, evidence aliases and dates/timestamps remain text where required to preserve the original representation. Check import values against the CSV, then duplicate for the next cutoff or period.
3. Outcome and review notes are manual review annotations, not automated formulas. Re-evaluate outcomes from original evidence whenever any row changes. Keep an untouched previous version for comparison; do not overwrite disputed facts to make a record look complete.
4. Set suggested views. Optionally convert original `cover.svg` to PNG and upload it as the page cover.

| Property | Suggested type |
|---|---|
| Row ref | Title |
| Project | Text |
| Round | Text |
| Version | Text |
| Pair ID | Text |
| Reviewer alias | Text |
| Author alias | Text |
| Reviewer group | Text |
| Author group | Text |
| Evidence ref | Text |
| Outcome | Select |
| Review note | Text |

## Review workflow

1. Define exact project/round/version and complete pseudonymous eligible reviewer/author roster with distinct alias, group alias, explicit nonnegative integer incoming/outgoing quotas and eligibility. Declare group policy (v1 different groups only in example). Invalid/duplicate roster or missing quotas hold affected scope; no actual assignment or ability inference.
2. Validate directed pairing records: unique admin pairing ID and ordered reviewer→author aliases, exact project/round/version, explicit evidence. Distinct eligible aliases; self-review forbidden, repeated same ordered pair duplicates hold all, group exclusion per declared policy, missing admin ID on populated logical directed pair holds. Unknown/ineligible aliases or wrong versions held. A→B and B→A distinct if valid.
3. Count valid directed pairs once toward outgoing reviewer and incoming author. Compare each count to explicitly required quota, including zero; report under/over per direction separately, unfilled=max(required-valid,0), excess=max(valid-required,0). Invalid pairs excluded; if roster/quota unknown hold those totals. Held rows may affect final allocation, counts represent valid supplied subset only.
4. Report per-person counts and global slot coverage capped at quota per person: sum min(valid,required)/sum required independently incoming/outgoing, null if denominator unknown/zero. Preserve logical pair held count including known missing ID. No grading, ranking, actual allocation changes, student identifiers, or claim anonymity.

## Suggested views (manual)

- Filter valid pair rows and group reviewer for outgoing; group author for incoming. Compare against authoritative independent eligible roster quotas, including zero; count distinct directed edge only.
- Hold view: duplicate, self, unknown/blank IDs and incompatible groups; no actual assignments or student contact.

## Synthetic example check

Synthetic roster P1 groupA, P2 groupB, P3 groupC each quota1 incoming/1 outgoing; P4 groupA quotas0/0; all eligible; exact project PRJ1 ROUND1 V2 different groups only. Two valid pairs of six logical directed edges. Outgoing P1/P2/P3/P4=1/1/0/0; incoming=0/1/1/0. Both quota coverage2/3; held subset means not complete. This combined flattened pair table needs separate roster evidence; do not infer quota from listed pair rows.

## Limits and privacy

- Use fictional aliases or authorized private metadata only; no real guest, learner, student, employee or account identities, personal/health data, credentials or access links. Reference aliases supplied only, not independent verification.
- Read-only evidence review; do not assign seats/groups, contact, grade, make payments or orders, change licenses/accounts or claim certification, safety, legal or vendor compliance.
- Pseudonymous fictional group aliases only. No actual student work, personal identity, grading, sentiment, peer ranking or assigning reviewers. No inference of group membership.
- Directed pair v1; invalid/self/repeated/incompatible pairs excluded. Show count beyond quota separately; cannot offset another person deficit.

[Public comparator](https://tlc.sols.asu.edu/support/canvas/canvas-peer-review-activities) is a market-reference link only. No artwork or commercial templates copied, no marketplace listing or sale implied. This is a portable Markdown/CSV kit, not a native Notion workspace or automated live integration.
