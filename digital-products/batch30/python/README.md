# Peedeefff | Batch 30 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. Synthetic fictional puzzle metadata and supplied keys only. No copied puzzles, real customer records, external actions, crossword or Sudoku solving, uniqueness claims, dictionary verification, gamble/prize or wagering. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim . Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Strict bounded integer comparisons and uppercase ASCII tokens only. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Puzzle Crossword Shared Start Number Audit

Exactly three explicit fictional entries. Rank distinct start cells row-major; same cell across/down share a number; duplicate direction at cell held. Not a complete crossword validator.

Input CSV columns:

- puzzle-crossword-shared-start-number-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence

- puzzle-crossword-shared-start-number-audit.records.csv: scope version record_id admin observed_at evidence row column direction claimed_number

Example: python puzzle_crossword_shared_start_number_audit.py samples/puzzle-crossword-shared-start-number-audit.authorities.csv samples/puzzle-crossword-shared-start-number-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/puzzle-crossword-shared-start-number-audit.expected.json. Workflow diagram: diagrams/puzzle-crossword-shared-start-number-audit.svg.

## Puzzle Crossword Intersection Letter Audit

One supplied across and one down entry, uppercase 2–8 letters, bounded 10x10. Require a true crossing; offsets zero-based and crossing letters compared. Does not construct or solve puzzle.

Input CSV columns:

- puzzle-crossword-intersection-letter-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence

- puzzle-crossword-intersection-letter-audit.records.csv: scope version record_id admin observed_at evidence row column direction letters

Example: python puzzle_crossword_intersection_letter_audit.py samples/puzzle-crossword-intersection-letter-audit.authorities.csv samples/puzzle-crossword-intersection-letter-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/puzzle-crossword-intersection-letter-audit.expected.json. Workflow diagram: diagrams/puzzle-crossword-intersection-letter-audit.svg.

## Puzzle Wordsearch Exact Occurrence Audit

Exactly four supplied uppercase rows, three-letter nonpalindromic target, eight compass directions. Enumerate all 48 in-bounds directed paths; require unique occurrence matching declared location.

Input CSV columns:

- puzzle-wordsearch-exact-occurrence-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence target claimed_row claimed_column claimed_direction

- puzzle-wordsearch-exact-occurrence-audit.records.csv: scope version record_id admin observed_at evidence row letters

Example: python puzzle_wordsearch_exact_occurrence_audit.py samples/puzzle-wordsearch-exact-occurrence-audit.authorities.csv samples/puzzle-wordsearch-exact-occurrence-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/puzzle-wordsearch-exact-occurrence-audit.expected.json. Workflow diagram: diagrams/puzzle-wordsearch-exact-occurrence-audit.svg.

## Puzzle Scramble Letter Multiplicity Audit

Exact alphabet histogram comparison, including repeated letters and absent letters, and a different order. No dictionary or solution claim.

Input CSV columns:

- puzzle-scramble-letter-multiplicity-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence

- puzzle-scramble-letter-multiplicity-audit.records.csv: scope version record_id admin observed_at evidence source candidate

Example: python puzzle_scramble_letter_multiplicity_audit.py samples/puzzle-scramble-letter-multiplicity-audit.authorities.csv samples/puzzle-scramble-letter-multiplicity-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/puzzle-scramble-letter-multiplicity-audit.expected.json. Workflow diagram: diagrams/puzzle-scramble-letter-multiplicity-audit.svg.

## Puzzle Bingo Pair Overlap Budget

Educational card metadata only; eight unique uppercase token aliases per card excluding unrepresented FREE center. Pair overlap compared with explicit cap, no gambling, prizes, or probability.

Input CSV columns:

- puzzle-bingo-pair-overlap-budget.authorities.csv: scope version expected complete admin from_at observed_at evidence cap

- puzzle-bingo-pair-overlap-budget.records.csv: scope version record_id admin observed_at evidence token1 token2 token3 token4 token5 token6 token7 token8

Example: python puzzle_bingo_pair_overlap_budget.py samples/puzzle-bingo-pair-overlap-budget.authorities.csv samples/puzzle-bingo-pair-overlap-budget.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/puzzle-bingo-pair-overlap-budget.expected.json. Workflow diagram: diagrams/puzzle-bingo-pair-overlap-budget.svg.

## Puzzle Mini Sudoku Key Consistency Audit

4x4 supplied clue and key only; zero blank clue, solution 1–4. Verify row, column, 2x2 box sets and clue agreement independently. Does not solve, assess uniqueness, or generate puzzles.

Input CSV columns:

- puzzle-mini-sudoku-key-consistency-audit.authorities.csv: scope version expected complete admin from_at observed_at evidence

- puzzle-mini-sudoku-key-consistency-audit.records.csv: scope version record_id admin observed_at evidence row clue solution

Example: python puzzle_mini_sudoku_key_consistency_audit.py samples/puzzle-mini-sudoku-key-consistency-audit.authorities.csv samples/puzzle-mini-sudoku-key-consistency-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/puzzle-mini-sudoku-key-consistency-audit.expected.json. Workflow diagram: diagrams/puzzle-mini-sudoku-key-consistency-audit.svg.
