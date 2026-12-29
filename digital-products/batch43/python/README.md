# Peedeefff | Batch 43 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic numeric booklet records only; no PDF/page content, actual print/printing settings, copyrighted text/art, or external action. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer page/leaf/count records; exact aliases and independent evidence, canonical field-edge trim, literal case-sensitive uppercase convention/sentinel. Held structural errors blank results; valid mismatches retain arithmetic. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Booklet Fixed Vs Minimal Signature Padding Audit

Synthetic page-count metadata only. Canonical fixed-size quotient and remainder, minimal tail rounds to next multiple of four, full fixed signature if tail nonempty. Compare nine independent claims. No PDF, page content, printing instructions or machine settings.

Input CSV columns:

- booklet-fixed-vs-minimal-signature-padding-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- booklet-fixed-vs-minimal-signature-padding-audit.records.csv: scope version record_id admin observed_at evidence unit pages signature_size claimed_q claimed_r claimed_signatures claimed_minimal_total claimed_minimal_blank claimed_minimal_sheets claimed_fixed_total claimed_fixed_blank claimed_fixed_sheets

Example: python booklet_fixed_vs_minimal_signature_padding_audit.py samples/booklet-fixed-vs-minimal-signature-padding-audit.authorities.csv samples/booklet-fixed-vs-minimal-signature-padding-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/booklet-fixed-vs-minimal-signature-padding-audit.expected.json. Workflow diagram: diagrams/booklet-fixed-vs-minimal-signature-padding-audit.svg.

## Booklet Saddle Sheet Four Position Claim Audit

Abstract supplied left-to-right signature position convention only, independent four distinct position/evidence records and page labels, compare exact canonical FL/FR/BL/BR. No actual imposition, page layout, printer operation or PDF.

Input CSV columns:

- booklet-saddle-sheet-four-position-claim-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit start_page signature_size sheet_index orientation

- booklet-saddle-sheet-four-position-claim-audit.records.csv: scope version record_id admin observed_at evidence unit position observed_page

Example: python booklet_saddle_sheet_four_position_claim_audit.py samples/booklet-saddle-sheet-four-position-claim-audit.authorities.csv samples/booklet-saddle-sheet-four-position-claim-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/booklet-saddle-sheet-four-position-claim-audit.expected.json. Workflow diagram: diagrams/booklet-saddle-sheet-four-position-claim-audit.svg.

## Booklet Three Section Side Parity Offset Audit

Three distinct ordered synthetic numeric sections and explicit odd/even target. Insert abstract blank when current pointer parity differs, carry derived offsets and compare claims. No PDF, content, layout, or print actions.

Input CSV columns:

- booklet-three-section-side-parity-offset-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit start claimed_total_blanks claimed_next

- booklet-three-section-side-parity-offset-audit.records.csv: scope version record_id admin observed_at evidence unit section position length side claimed_start claimed_end claimed_blank

Example: python booklet_three_section_side_parity_offset_audit.py samples/booklet-three-section-side-parity-offset-audit.authorities.csv samples/booklet-three-section-side-parity-offset-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/booklet-three-section-side-parity-offset-audit.expected.json. Workflow diagram: diagrams/booklet-three-section-side-parity-offset-audit.svg.

## Booklet Three Leaf Two Pass Permutation Audit

Three synthetic leaf aliases, independent first/second receipts per ordered position, compare declared reverse permutation and require same distinct set. No actual printer/printer setting, page handling or print recommendation.

Input CSV columns:

- booklet-three-leaf-two-pass-permutation-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit convention

- booklet-three-leaf-two-pass-permutation-audit.records.csv: scope version record_id admin observed_at evidence unit position first_alias second_alias first_receipt second_receipt

Example: python booklet_three_leaf_two_pass_permutation_audit.py samples/booklet-three-leaf-two-pass-permutation-audit.authorities.csv samples/booklet-three-leaf-two-pass-permutation-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/booklet-three-leaf-two-pass-permutation-audit.expected.json. Workflow diagram: diagrams/booklet-three-leaf-two-pass-permutation-audit.svg.

## Booklet Three Signature Complete Set Yield Audit

Three distinct synthetic count types, usable=total minus held, complete sets limited by minimum usable; leftover at complete capacity and deficit to independent target separate. Truthful shortfall held. No production action or purchase advice.

Input CSV columns:

- booklet-three-signature-complete-set-yield-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit target claimed_complete claimed_short

- booklet-three-signature-complete-set-yield-audit.records.csv: scope version record_id admin observed_at evidence unit signature total held claimed_usable claimed_leftover claimed_deficit

Example: python booklet_three_signature_complete_set_yield_audit.py samples/booklet-three-signature-complete-set-yield-audit.authorities.csv samples/booklet-three-signature-complete-set-yield-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/booklet-three-signature-complete-set-yield-audit.expected.json. Workflow diagram: diagrams/booklet-three-signature-complete-set-yield-audit.svg.

## Booklet Six Position Visible Folio Prefix Audit

Six distinct numeric metadata positions, binary visibility flags, exact uppercase BLANK sentinel distinct from absent field. Prefix counts increment only visible positions; compare observed sequence, numbered count and next label. No actual page content or PDF.

Input CSV columns:

- booklet-six-position-visible-folio-prefix-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit start claimed_numbered claimed_next

- booklet-six-position-visible-folio-prefix-audit.records.csv: scope version record_id admin observed_at evidence unit position visible observed

Example: python booklet_six_position_visible_folio_prefix_audit.py samples/booklet-six-position-visible-folio-prefix-audit.authorities.csv samples/booklet-six-position-visible-folio-prefix-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/booklet-six-position-visible-folio-prefix-audit.expected.json. Workflow diagram: diagrams/booklet-six-position-visible-folio-prefix-audit.svg.

Adversarial fixtures: in each example substitute its *.adversarial.csv for the matching authority/record input, then compare corresponding *.adversarial.expected.json. Each is verified separately by actual CLI tests.
