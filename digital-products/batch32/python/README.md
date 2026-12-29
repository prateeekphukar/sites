# Peedeefff | Batch 32 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic fictional recreational game aliases and integer scores only. No live competitors, actual standings/rankings, gambling or payouts, betting, results predictions, fixture scheduling, advice or external actions. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer scores, points, rounds and ranks as specified; explicit zero accepted only for nonnegative fields and never inferred. Signed score difference explicitly bounded.  Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Club Two Leg Swapped Side Aggregate Audit

Two completed games with swapped home/away aliases. Sum by identity not side; a tie remains unresolved, no other rule. Higher alias only when supplied totals align; not official results.

Input CSV columns:

- club-two-leg-swapped-side-aggregate-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence team_a team_b claimed_a claimed_b

- club-two-leg-swapped-side-aggregate-audit.records.csv: scope version record_id admin observed_at evidence leg home away state home_score away_score

Example: python club_two_leg_swapped_side_aggregate_audit.py samples/club-two-leg-swapped-side-aggregate-audit.authorities.csv samples/club-two-leg-swapped-side-aggregate-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/club-two-leg-swapped-side-aggregate-audit.expected.json. Workflow diagram: diagrams/club-two-leg-swapped-side-aggregate-audit.svg.

## Club Tied Trio Mini Table Audit

Three distinct fictional aliases initially tied; require exact unordered pair coverage, derive fictional 3/1/0 points and signed mini-score difference, compare claims. No final rank or actual sports advice.

Input CSV columns:

- club-tied-trio-mini-table-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence team_a team_b team_c overall_a overall_b overall_c claimed_points_a claimed_points_b claimed_points_c claimed_diff_a claimed_diff_b claimed_diff_c

- club-tied-trio-mini-table-audit.records.csv: scope version record_id admin observed_at evidence home away state home_score away_score

Example: python club_tied_trio_mini_table_audit.py samples/club-tied-trio-mini-table-audit.authorities.csv samples/club-tied-trio-mini-table-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/club-tied-trio-mini-table-audit.expected.json. Workflow diagram: diagrams/club-tied-trio-mini-table-audit.svg.

## Club Shared Competition Rank Reconcile

Four supplied practice aliases; lexicographic key points, derived difference, scored-for. Rank is 1 plus count strictly better, sharing and skipping tied positions. No official ranking.

Input CSV columns:

- club-shared-competition-rank-reconcile.authorities.csv: scope version expected complete admin from_at observed_at evidence

- club-shared-competition-rank-reconcile.records.csv: scope version record_id admin observed_at evidence team points score_for score_against claimed_rank

Example: python club_shared_competition_rank_reconcile.py samples/club-shared-competition-rank-reconcile.authorities.csv samples/club-shared-competition-rank-reconcile.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/club-shared-competition-rank-reconcile.expected.json. Workflow diagram: diagrams/club-shared-competition-rank-reconcile.svg.

## Club Semifinal Final Participant Provenance

Four unique synthetic seeds, two explicit completed semifinals with orientation independent, compare winner provenance to ordered final slots. Ties unresolved; no live tournament decisions.

Input CSV columns:

- club-semifinal-final-participant-provenance.authorities.csv: scope version expected complete admin from_at observed_at evidence seed_a seed_b seed_c seed_d final_slot_one final_slot_two

- club-semifinal-final-participant-provenance.records.csv: scope version record_id admin observed_at evidence semi home away state home_score away_score

Example: python club_semifinal_final_participant_provenance.py samples/club-semifinal-final-participant-provenance.authorities.csv samples/club-semifinal-final-participant-provenance.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/club-semifinal-final-participant-provenance.expected.json. Workflow diagram: diagrams/club-semifinal-final-participant-provenance.svg.

## Club Three Team Bye Round Partition Audit

Three explicit rounds, each a two-alias pair and one bye; verify full partition as well as unordered pair and bye once. No scheduling actions or scores.

Input CSV columns:

- club-three-team-bye-round-partition-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence team_a team_b team_c

- club-three-team-bye-round-partition-audit.records.csv: scope version record_id admin observed_at evidence round played_one played_two bye

Example: python club_three_team_bye_round_partition_audit.py samples/club-three-team-bye-round-partition-audit.authorities.csv samples/club-three-team-bye-round-partition-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/club-three-team-bye-round-partition-audit.expected.json. Workflow diagram: diagrams/club-three-team-bye-round-partition-audit.svg.

## Club Four Player Rotating Partner Audit

Four distinct fictional players, three rounds and full partition each; independently count all six unordered partner/opponent pairs. Educational recreation only, no wagers or actual scheduling.

Input CSV columns:

- club-four-player-rotating-partner-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence player_a player_b player_c player_d

- club-four-player-rotating-partner-audit.records.csv: scope version record_id admin observed_at evidence round side_one_a side_one_b side_two_a side_two_b

Example: python club_four_player_rotating_partner_audit.py samples/club-four-player-rotating-partner-audit.authorities.csv samples/club-four-player-rotating-partner-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/club-four-player-rotating-partner-audit.expected.json. Workflow diagram: diagrams/club-four-player-rotating-partner-audit.svg.
