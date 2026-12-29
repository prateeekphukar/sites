# Peedeefff | Batch 39 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic floral count arithmetic records only; no actual flower care, substitutions, ordering, pricing, allocations, procurement or external actions. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer counts and supplied ratio parameters. Exact integer arithmetic, explicit zero vs unknown. Held structural errors blank results; valid mismatches retain derived arithmetic. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Floral Loss Basis Grossup Vs Additive Audit

Synthetic integer counts, explicitly supplied basis points, compare additive versus division-based gross-up ceilings and gap. No actual loss assumptions, flower advice, quantities to purchase or procurement.

Input CSV columns:

- floral-loss-basis-grossup-vs-additive-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- floral-loss-basis-grossup-vs-additive-audit.records.csv: scope version record_id admin observed_at evidence unit net_count loss_bps claimed_additive claimed_grossup claimed_gap

Example: python floral_loss_basis_grossup_vs_additive_audit.py samples/floral-loss-basis-grossup-vs-additive-audit.authorities.csv samples/floral-loss-basis-grossup-vs-additive-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/floral-loss-basis-grossup-vs-additive-audit.expected.json. Workflow diagram: diagrams/floral-loss-basis-grossup-vs-additive-audit.svg.

## Floral Two Bunch Size Bounded Cover Claim Audit

Synthetic bounded two-size covering arithmetic, enumerate at most 49 integer pairs and compare fictional claim with lexicographic excess/count/lowest-i tie rule. Infeasible null counts and held. No order, real pack or procurement recommendation.

Input CSV columns:

- floral-two-bunch-size-bounded-cover-claim-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit pack_a pack_b demand claimed_i claimed_j claimed_total claimed_excess claimed_feasible

- floral-two-bunch-size-bounded-cover-claim-audit.records.csv: scope version record_id admin observed_at evidence unit pack size cap

Example: python floral_two_bunch_size_bounded_cover_claim_audit.py samples/floral-two-bunch-size-bounded-cover-claim-audit.authorities.csv samples/floral-two-bunch-size-bounded-cover-claim-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/floral-two-bunch-size-bounded-cover-claim-audit.expected.json. Workflow diagram: diagrams/floral-two-bunch-size-bounded-cover-claim-audit.svg.

## Floral Two Variety Zero Remainder Cycle Audit

Two distinct synthetic count aliases. Reduced divisibility cycle per alias by GCD, then least common multiple and exact quotient for each. No actual design or flower quantity purchase advice.

Input CSV columns:

- floral-two-variety-zero-remainder-cycle-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit variety_a variety_b claimed_cycle_a claimed_cycle_b claimed_lcm claimed_bunch_a claimed_bunch_b

- floral-two-variety-zero-remainder-cycle-audit.records.csv: scope version record_id admin observed_at evidence unit variety per_design per_bunch

Example: python floral_two_variety_zero_remainder_cycle_audit.py samples/floral-two-variety-zero-remainder-cycle-audit.authorities.csv samples/floral-two-variety-zero-remainder-cycle-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/floral-two-variety-zero-remainder-cycle-audit.expected.json. Workflow diagram: diagrams/floral-two-variety-zero-remainder-cycle-audit.svg.

## Floral Integer Substitution Ratio Residual Audit

Two distinct synthetic count roles with explicitly supplied ratio. Integer complete batches constrained by both unmet required and available arithmetic, report residuals and compare claims. No real substitution, sourcing or allocation advice.

Input CSV columns:

- floral-integer-substitution-ratio-residual-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit primary_alias substitute_alias target required_ratio available_ratio claimed_batches claimed_equivalent claimed_used claimed_unmet claimed_unused

- floral-integer-substitution-ratio-residual-audit.records.csv: scope version record_id admin observed_at evidence unit alias role count

Example: python floral_integer_substitution_ratio_residual_audit.py samples/floral-integer-substitution-ratio-residual-audit.authorities.csv samples/floral-integer-substitution-ratio-residual-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/floral-integer-substitution-ratio-residual-audit.expected.json. Workflow diagram: diagrams/floral-integer-substitution-ratio-residual-audit.svg.

## Floral Balanced Stem Count Quotient Remainder Audit

Synthetic quotient/remainder distribution arithmetic, count low/high groups with maximum and supplied interval. Valid truthful out-of-bound result held. No actual floral allocation, design or purchasing.

Input CSV columns:

- floral-balanced-stem-count-quotient-remainder-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit

- floral-balanced-stem-count-quotient-remainder-audit.records.csv: scope version record_id admin observed_at evidence unit total group_count lower upper claimed_quotient claimed_remainder claimed_low_count claimed_high_count claimed_max claimed_within

Example: python floral_balanced_stem_count_quotient_remainder_audit.py samples/floral-balanced-stem-count-quotient-remainder-audit.authorities.csv samples/floral-balanced-stem-count-quotient-remainder-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/floral-balanced-stem-count-quotient-remainder-audit.expected.json. Workflow diagram: diagrams/floral-balanced-stem-count-quotient-remainder-audit.svg.

## Floral Two Role Flex Pool Coverage Bound Audit

Distinct synthetic role aliases and independently evidenced flex pool. Compute nonnegative role shortages, use flex once algebraically for a coverage bound without assigning it to particular roles. No actual allocation, purchase or substitution advice.

Input CSV columns:

- floral-two-role-flex-pool-coverage-bound-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence unit role_a role_b flex_alias claimed_deficit_a claimed_deficit_b claimed_uncovered claimed_unused_flex claimed_covered

- floral-two-role-flex-pool-coverage-bound-audit.records.csv: scope version record_id admin observed_at evidence unit alias role demand supply

Example: python floral_two_role_flex_pool_coverage_bound_audit.py samples/floral-two-role-flex-pool-coverage-bound-audit.authorities.csv samples/floral-two-role-flex-pool-coverage-bound-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/floral-two-role-flex-pool-coverage-bound-audit.expected.json. Workflow diagram: diagrams/floral-two-role-flex-pool-coverage-bound-audit.svg.
