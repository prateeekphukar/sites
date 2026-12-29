# Peedeefff | Batch 18 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read supplied CSV only, JSON to stdout. No authentication, accounts, music, audio, notation, lyrics, media, actual game titles or rules, external data or external actions. All fixtures are invented aliases. These are evidence review tools, not training, health, platform compliance, game-rule advice or verification of real-world events. Use copied records; held rows require human review. A held result is not a completed reconciliation. Evidence timestamps and cutoff require explicit timezone; cutoff inclusive. Date-only play-session metadata is strict ISO; UTC cutoff date. Wholly blank input rows ignored, populated missing logical keys held. Headers exact names (additional columns ignored); UTF-8; IDs case-sensitive, all field edges trimmed. Quantities are integer synthetic numeric metadata; signed unitless points only for non-gambling tabletop review. Ratio strings rounded to six decimals; zero denominator null. Exit 2 means invalid input file/cutoff. Statuses are JSON; exit 0 does not imply all aligned. No automatic changes.

Run from this directory: `python -m unittest -v test_utilities.py`.

## Music Practice Tempo Condition Evidence

Synthetic numeric metadata only. Explicit exercise/section/context and same exact revision/beat-unit alias, human-recorded quality score on declared 0–100 scale. BPM positive integer; practice minutes explicit nonnegative integer. No audible material or reconstructive timing sequences, pitches, rhythm, songs, performance inference, recommendations or actual instrument use.

Input columns:

- `music-practice-tempo-condition-evidence.conditions.csv`: `exercise section revision context beat_unit target_bpm quality_threshold condition_admin snapshot_at evidence`

- `music-practice-tempo-condition-evidence.attempts.csv`: `exercise section revision context beat_unit observed_bpm quality_score practice_minutes attempt_id observed_at evidence`

Example: `python music_practice_tempo_condition_evidence.py samples/music-practice-tempo-condition-evidence.conditions.csv samples/music-practice-tempo-condition-evidence.attempts.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/music-practice-tempo-condition-evidence.expected.json`. Workflow diagram: [SVG](diagrams/music-practice-tempo-condition-evidence.svg).

## Music Recital Running Order Duration Audit

Generic slot aliases with declared version/order, aggregate slot/transition duration seconds only. Explicit zero distinct from absent. Complete unique matching order required before event totals; optional window is user-declared, no estimated duration, song names, music reconstruction, scheduling or publication.

Input columns:

- `music-recital-running-order-duration-audit.events.csv`: `event revision window_seconds event_admin snapshot_at evidence`

- `music-recital-running-order-duration-audit.slots.csv`: `event revision slot position planned_seconds transition_seconds slot_admin snapshot_at evidence`

- `music-recital-running-order-duration-audit.observations.csv`: `event revision slot position observed_seconds transition_seconds observation_id observed_at evidence`

Example: `python music_recital_running_order_duration_audit.py samples/music-recital-running-order-duration-audit.events.csv samples/music-recital-running-order-duration-audit.slots.csv samples/music-recital-running-order-duration-audit.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/music-recital-running-order-duration-audit.expected.json`. Workflow diagram: [SVG](diagrams/music-recital-running-order-duration-audit.svg).

## Podcast Chapter Marker Version Audit

Declared final episode duration and revision, explicit ordered chapter keys; manually recorded start marker milliseconds only. Within [0,duration), first zero if declared, strictly increasing and meets user-supplied optional spacing; coverage refers to recorded markers, not validated ordering. No audio, transcript, playback, titles, platform rule or publishing claims.

Input columns:

- `podcast-chapter-marker-version-audit.episodes.csv`: `episode revision duration_ms first_zero min_spacing_ms episode_admin snapshot_at evidence`

- `podcast-chapter-marker-version-audit.required.csv`: `episode revision chapter position chapter_admin snapshot_at evidence`

- `podcast-chapter-marker-version-audit.markers.csv`: `episode revision chapter start_ms marker_id observed_at evidence`

Example: `python podcast_chapter_marker_version_audit.py samples/podcast-chapter-marker-version-audit.episodes.csv samples/podcast-chapter-marker-version-audit.required.csv samples/podcast-chapter-marker-version-audit.markers.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/podcast-chapter-marker-version-audit.expected.json`. Workflow diagram: [SVG](diagrams/podcast-chapter-marker-version-audit.svg).

## Podcast Platform Release Field Reconcile

Manually declared versioned release fields by required platform alias; exact metadata including synthetic title/artwork aliases, unsigned integer duration/episode number and explicit scheduled/published/not_published state. Known logical platform missing administrative baseline ID remains required. No media, upload, login, publishing or actual analytics.

Input columns:

- `podcast-platform-release-field-reconcile.required.csv`: `episode platform revision title_alias duration_ms episode_number artwork_alias release_state required baseline_admin snapshot_at evidence`

- `podcast-platform-release-field-reconcile.observations.csv`: `episode platform revision title_alias duration_ms episode_number artwork_alias release_state observation_id observed_at evidence`

Example: `python podcast_platform_release_field_reconcile.py samples/podcast-platform-release-field-reconcile.required.csv samples/podcast-platform-release-field-reconcile.observations.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/podcast-platform-release-field-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/podcast-platform-release-field-reconcile.svg).

## Tabletop Play Session Record Reconcile

Non-gambling synthetic session metadata exact date, game/edition aliases, declared vs recorded duration and state. Explicit zero duration valid. Distinct required participation aliases and present/absent evidence, missing administrative alias retained in known denominator. No real game title/rules, identities, actual outcomes, ranking or stakes.

Input columns:

- `tabletop-play-session-record-reconcile.sessions.csv`: `session game edition date expected_minutes expected_state session_admin snapshot_at evidence`

- `tabletop-play-session-record-reconcile.expected.csv`: `session participant roster_admin snapshot_at evidence`

- `tabletop-play-session-record-reconcile.observations.csv`: `session game edition date duration_minutes state observation_id observed_at evidence`

- `tabletop-play-session-record-reconcile.participants.csv`: `session game edition participant presence participant_record observed_at evidence`

Example: `python tabletop_play_session_record_reconcile.py samples/tabletop-play-session-record-reconcile.sessions.csv samples/tabletop-play-session-record-reconcile.expected.csv samples/tabletop-play-session-record-reconcile.observations.csv samples/tabletop-play-session-record-reconcile.participants.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/tabletop-play-session-record-reconcile.expected.json`. Workflow diagram: [SVG](diagrams/tabletop-play-session-record-reconcile.svg).

## Tabletop Round Score Total Evidence

Non-gambling synthetic unitless signed integer points only. Declared reported total and exact required round keys, same session/revision/game/participant. Explicit zero distinct from absent; sum and signed difference only if complete. No game-specific scoring rules, ranking, win determination, stakes, payouts or real identities.

Input columns:

- `tabletop-round-score-total-evidence.totals.csv`: `session game revision participant reported_total total_admin snapshot_at evidence`

- `tabletop-round-score-total-evidence.required.csv`: `session game revision participant round_key round_admin snapshot_at evidence`

- `tabletop-round-score-total-evidence.points.csv`: `session game revision participant round_key points observation_id observed_at evidence`

Example: `python tabletop_round_score_total_evidence.py samples/tabletop-round-score-total-evidence.totals.csv samples/tabletop-round-score-total-evidence.required.csv samples/tabletop-round-score-total-evidence.points.csv --as-of 2027-01-01T12:00:00+00:00`

Compare with `samples/tabletop-round-score-total-evidence.expected.json`. Workflow diagram: [SVG](diagrams/tabletop-round-score-total-evidence.svg).
