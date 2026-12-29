# Trustworthy recurring reports, document distribution and membership evidence — six Python CLI kits

Six original independent Python 3.10+ standard-library utilities. They read UTF-8 CSV files and print deterministic JSON to stdout. No external dependencies, credentials, connections, account changes, real sending, file deletion, payment, or access enforcement. All examples are invented opaque aliases. Keep actual client/member information, private evidence, file locations and financial details private. Outputs review supplied record agreement, not proof of real-world authenticity, regulatory compliance or completed actions.

## Start here

1. Copy the relevant `.py`, listed sample CSVs, expected JSON and guide into a private working folder. Open a terminal there. On Windows use `py -3 -B` instead of `python3 -B` if necessary.
2. Run the exact command listed below, viewing expected JSON beside stdout. Each script can run alone without the other five programs. Replace fictional rows in copies while preserving headers. CSVs exported from spreadsheets should contain values, not formulas. IDs and exact revision/period/currency labels are case-sensitive; outer whitespace is stripped; explicitly choose stable unique aliases.
3. `--as-of` is required. Use a timezone-aware ISO timestamp, e.g. `2027-01-01T12:00Z` or equivalent offset. Assume the chosen input files belong to a consistent snapshot; don't invent a missing time or evidence reference. Evidence references are supplied opaque IDs, not authenticated links or file reads. Review all held and unexpected rows before interpreting metrics. An empty result or zero denominator is not a successful review.
4. Exit 0 means JSON produced, not that the check passed; exit 2 means an invalid cutoff, malformed CSV or missing/duplicate header. Redirect stdout only to a new output file (e.g. `> review.json`), never an input. This doesn't modify input files.
5. Run `python3 -B -m unittest -q test_utilities.py` in this directory for actual sample CLI comparisons and negative-case checks. Tests use stdlib temporary synthetic CSV copies.

## 1. Report source freshness cutoff gate

[Original workflow graphic](diagrams/report_source_freshness_cutoff_gate.svg)

A report owner records every required and optional source and the maximum allowed age of a successful refresh in minutes (zero permitted as an exact-cutoff requirement). Export refresh records including explicit outcome and evidence reference, not a guessed timestamp from a file name.

```sh
python3 -B report_source_freshness_cutoff_gate.py samples/freshness-sources.csv samples/freshness-refreshes.csv --as-of 2027-01-01T12:00Z
```

- Sources: `source_id,required,max_age_minutes`; required `yes|no`. Refreshes: `refresh_id,source_id,finished_at,outcome,evidence_ref`; outcome `success|failed`.
- Each source needs exactly one declaration. Duplicate refresh IDs or evidence IDs, tied timestamps, unknown outcomes, blank facts, future or timezone-less timestamp hold the source. Latest event must be successful; a failure after a prior good refresh is not concealed by choosing the older success. Actual age uses elapsed UTC seconds; exact threshold passes, one extra second is stale. Optional source outcomes are reported separately from required gate; undeclared source or ambiguous declaration prevents a full pass.
- Fixture: S1 exactly 60 minutes old passes; S2 stale; S3 latest failed; S4 no refresh; S5 future held; optional S6 fresh. Required count 5, required fresh 1. Explicit required declaration may be unknown if invalid, so report gate false rather than assume optional. Freshness does not prove data accuracy or completeness.

## 2. Report required partition coverage

[Original workflow graphic](diagrams/report_required_partition_coverage.svg)

Declare expected export partitions from the reporting calendar or authoritative expected inventory, not from the received export itself. One partition ID per source and per expected reporting slice; use distinct IDs for repeated periods, e.g. `day-2027-01-01`. Compare received evidence on the exact key and exact timezone-aware start/end interval.

```sh
python3 -B report_required_partition_coverage.py samples/partitions-required.csv samples/partitions-received.csv --as-of 2027-01-01T12:00Z
```

- Required: `source_id,partition_id,period_start,period_end`; received: `record_id,source_id,partition_id,period_start,period_end,received_at,evidence_ref,checksum` (64 lowercase hex characters representing supplied SHA-256; no file hashing/authentication performed).
- A known period must satisfy start < end <= cutoff; received date must be at/after end and no later than cutoff. Duplicate keys hold even if values match; duplicate received record or evidence references hold. Wrong boundaries, unknown data, invalid checksum format, missing or unexpected batches reported. The denominator is distinct **required** keys including held requirements, never raw received counts or unexpected exports. Empty expected inventory gives null coverage and no full pass.
- Fixture S1/P1 covered, P2 missing, S2/P3 mismatch, P4 duplicate, S3/P5 duplicate evidence, S4/P6 unexpected. 1 of 5 expected keys, fraction 0.2. A structurally valid checksum string alone never proves content integrity.

## 3. Controlled document distribution acknowledgement

[Original workflow graphic](diagrams/controlled_document_distribution_acknowledgement.svg)

Use the authoritative current issued revision register, the recipient alias assignment list and recorded receipt/acknowledgement evidence. Record only documented facts, not inferred understanding or approval. If the same recipient receives a distinct document, use the composite document/recipient pair.

```sh
python3 -B controlled_document_distribution_acknowledgement.py samples/document-current.csv samples/document-recipients.csv samples/document-ack.csv --as-of 2027-01-01T12:00Z
```

- Documents: `doc_id,revision,issued_at,issue_evidence`; recipients: `doc_id,recipient_id`; acknowledgements: `ack_id,doc_id,recipient_id,revision,received_at,acknowledged_at,evidence_ref`.
- One master row per document and one assignment/ack per exact pair. Duplicate or missing master/assignment/ack records held; stable receipt evidence must be unique and current revision exact. Enforce issued <= received <= acknowledged <= cutoff. No evidence means missing acknowledgement; no assigned recipient means unexpected. Documents without assignments separately listed and full pass unavailable.
- Fixture D1/P1 exact acknowledgement, D1/P2 wrong revision, D1/P3 missing, D2/P4 out-of-order dates held, D2/P5 duplicate held, D2/P6 unexpected; D3 has no designated recipients. No emails, file sharing, document changes or inference that a person read or understood anything.

## 4. Superseded document copy retrieval audit

[Original workflow graphic](diagrams/superseded_document_copy_retrieval_audit.svg)

Document the authoritative current issued revision and explicit known copy inventory. For a noncurrent alias, record one distinct verified withdrawal/replacement event. This is a known-register reconciliation, not discovery of all copies; do not treat missing register rows as deleted.

```sh
python3 -B superseded_document_copy_retrieval_audit.py samples/retrieval-current.csv samples/retrieval-copies.csv samples/retrieval-events.csv --as-of 2027-01-01T12:00Z
```

- Documents: `doc_id,current_revision,issued_at,issue_evidence`; copies: `copy_id,doc_id,location_alias,recorded_revision`; events: `event_id,copy_id,action,replacement_revision,event_at,evidence_ref`. Only action `withdrawn` (blank replacement) or `replaced` (exact current revision). Enter historical version labels confirmed by the owner; the script compares equality, not version ordering.
- Require a unique master, copy and event, unique evidence reference, event at/after current issuance and no later than cutoff. Missing, contradictory and unrecognized evidence remains unresolved, even if user thinks old copies were removed. A current recorded copy needs no event; a withdrawal on a current record is held.
- Fixture C1 withdrawal recorded, C2 correct replacement, C3 missing evidence, C4 current, C5 wrong replacement, C6 duplicate inventory held, C7 unexpected event. No file system searches, access revocation, deletion, modification or compliance claim.

## 5. Membership dues evidence allocation (record review only)

[Original workflow graphic](diagrams/membership_dues_evidence_allocation.svg)

Use one explicit obligation per member/period/currency and matching recorded **confirmed** receipt with matching member, period and currency. Amounts are nonnegative integer minor units in each currency, e.g. 1000 in USD minor units with two decimal places means USD 10.00. Configure the period labels and currency minor-unit convention yourself. No exchange rates, currency combining, tax or financial judgment. Use aliases, never bank/card numbers or personal data. No actual charging, collections, access enforcement, door entry changes or balance notice.

```sh
python3 -B membership_dues_evidence_allocation.py samples/dues-obligations.csv samples/dues-receipts.csv samples/dues-allocations.csv --as-of 2027-01-01T12:00Z
```

- Obligations: `obligation_id,member_id,period,currency,disposition,due_minor,evidence_ref`; disposition `due|waived|exempt` with explicit evidence, due positive for `due`, zero for `waived|exempt`.
- Receipts: `receipt_id,member_id,period,currency,amount_minor,received_at,status,evidence_ref`; status must be `confirmed`, positive amount, explicit date <= cutoff and unique evidence.
- Allocations: `allocation_id,receipt_id,obligation_id,allocated_minor`; positive, unique allocation ID and receipt/obligation pair. Every referenced receipt must be unique and valid, exact member/period/currency matched, sum allocated not more than receipt amount. Unallocated receipt fraction or lack of allocation reported separately; whole affected receipt held if any allocation contradictory, allowing other independent receipts to be reviewed. Duplicate/missing obligation master or repeated member/period/currency held. Nonmatching status does not establish what anyone actually owes or is authorized to access.
- Fixture O1 exact 1000; O2 partial 400/1000; O3 explicitly waived; O4 overallocated receipt held; O5 wrong currency held; O6 missing allocation; O7 evidenced 1200 vs recorded 1000 flagged over. Per-obligation minor-unit quantities only; null if allocation evidence conflicted. No summed currencies or real-world payment proof.

## 6. Membership roster effective status reconciliation

[Original workflow graphic](diagrams/membership_roster_effective_status_reconcile.svg)

Compare explicit roster snapshot at the exact cutoff against effective-dated status history. No inference from payment, appointment attendance, financial state or contact. Include all recorded prior transitions for the member; if historical coverage is incomplete the result is held or incomplete.

```sh
python3 -B membership_roster_effective_status_reconcile.py samples/roster-snapshot.csv samples/roster-events.csv --as-of 2027-01-01T12:00Z
```

- Roster: `member_id,snapshot_status,snapshot_at,evidence_ref`; snapshot `active|paused|left`, snapshot at cutoff exactly. Events: `event_id,member_id,effective_at,transition,evidence_ref`; transition `join|active|pause|resume|leave`.
- State machine: `join` from absent/left → active; `active` confirms already active; `pause` active → paused; `resume` paused → active; `leave` active/paused → left. Explicit rejoin from left allowed. No implicit initial state. Valid future events counted separately, not applied; exact cutoff included. Missing history, duplicate IDs/evidence, duplicate effective timestamps or impossible transitions held; unknown/invalid future evidence also causes hold rather than invented state.
- Fixture M1 active with one future leave excluded, M2 paused vs active mismatch, M3 left matched, M4 unsupported resume held, M5 same instant conflict held, M6 no history. No notification, membership/access change or payment action.

## Scope and quality

Each workflow is distinct: age vs required record completeness, exact recipient acknowledgement vs historical copy retrieval, receipt allocation vs status history. Schemas are standalone CSV input conventions; other formats may choose different bounded representations. No automatic interoperability asserted. Charts/diagrams are original, fictional and explanatory; no third-party code, graphics or listing text copied. The scripts are not legal/financial/ISO or other compliance advice and don't authenticate evidence.
