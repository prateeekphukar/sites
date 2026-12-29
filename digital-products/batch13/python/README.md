# Product photo evidence, subtitle metadata and print geometry review — 6 Python CLI kits

Six original standalone Python 3.10+ standard-library utilities. Each reads synthetic UTF-8 CSV metadata and prints deterministic JSON. No packages, network, actual product photos, art, video/audio, subtitles/transcripts, music, third-party assets, passwords, real client records, file edits/resizing/retiming, translation, automated export, submission, purchase or external actions. Outputs compare supplied metadata; they do not authenticate evidence, verify visual quality, audiovisual synchronization, copyright permission, localization quality, printer acceptance or compliance, or guarantee anything was actually generated.

## Start here

1. Copy the selected script, its sample CSVs, expected JSON, diagram and guide into a private working folder. Open a terminal there. Windows users can substitute `py -3 -B` for `python3 -B`.
2. Run the documented command. Replace example rows in copies while preserving the exact headers; export values, not spreadsheet formulas. IDs, versions, format, unit and role labels are case-sensitive after trimming surrounding spaces. Evidence aliases are opaque record references, not authenticated files. Keep real identifiers, URLs, client assets or caption contents private, never upload to a public repo.
3. Explicitly provide a timezone-aware `--as-of`, e.g. 2027-01-01T12:00Z or the equivalent 2027-01-01T17:30+05:30. Input snapshots must equal cutoff where specified, events not after cutoff. No guessing of stale timestamps. True zero differs from absent/unknown: invalid rows held, null means unassessable. Decimal inputs up to six fractional digits (no exponent, thousands separator or infinity), bounded magnitudes 1 billion; calculations at precision 50, six decimal outputs as strings rounded half-even. Counts/pixel dimensions and cue times are bounded integers; compare exact facts before display rounding.
4. Exit 0 means JSON generated, **not** actual approval or completed action. Exit 2 indicates malformed cutoff/CSV, missing or duplicate headers or whole-file failure. Redirect stdout only to a new filename (e.g. `> review.json`), never input. No edits performed.
5. Run `python3 -B -m unittest -q test_utilities.py`. Tests run each actual CLI against independent hand-expected JSON and synthetic invalid CSV modifications.

## 1. Product photo shot variant coverage

[Original process diagram](diagrams/product_photo_shot_variant_coverage.svg)

Declare required and optional shots using an opaque product/variant key, angle and role aliases, known required version, snapshot cutoff and distinct evidence refs. Compare submitted capture metadata and asset aliases, not pixels or media. A file listed as captured does not prove it exists, is original, or has appropriate style.

```sh
python3 -B product_photo_shot_variant_coverage.py samples/shot-requirements.csv samples/shot-captures.csv --as-of 2027-01-01T12:00Z
```

- Required/optional list: `sku,variant,angle,role,version,required,snapshot_at,evidence_ref`. Required flag `yes|no`. One current version per exact composite SKU/variant/angle/role, snapshot cutoff exactly. 
- Captures: `capture_id,sku,variant,angle,role,version,asset_alias,captured_at,evidence_ref`. Require distinct capture, asset and evidence aliases; repeated asset references held even if a real reuse might be allowed under some other workflow. Explicit current version; capture dated no later than cutoff. Duplicate requirement or captures for same key, unknown version, blank, reused asset/evidence, unexpected shot held or reported.
- Required denominator counts distinct declared required keys, never optional shots or additional captures. Ambiguous/conflicting required flags mean denominator and fraction null; duplicated requirements count one required key if flag consistently required but remain held. Coverage 0 means no verified required capture when positive known denominator, not image quality. No required keys yields null and no full pass. Optional missing is separate, but an invalid optional or unexpected capture prevents full alignment.
- Fixture 1/5 required key captured with exact metadata, optional back shot excluded from denominator, missing side, stale version, two reused-asset aliases held and extra SKU unexpected. No photographs opened or created.

## 2. Photo selected export variant reconcile

[Original process diagram](diagrams/photo_selected_export_variant_reconcile.svg)

Start with explicitly approved source asset ID/version record. Declare expected rendition key, exact format label, width/height in integer pixels. Compare supplied output metadata and independent evidence. Approval is a **recorded state**, not an assessment by this script.

```sh
python3 -B photo_selected_export_variant_reconcile.py samples/export-sources.csv samples/export-requirements.csv samples/export-observed.csv --as-of 2027-01-01T12:00Z
```

- Sources: `asset_id,approved_version,state,approved_at,evidence_ref`, exactly one master; state must explicitly equal approved, time <= cutoff.
- Renditions: `asset_id,version,rendition_key,format,pixel_width,pixel_height,evidence_ref`. Unique rendition key per asset, positive integer dimensions requested. Expected version matches approved version. 
- Observed exports: `export_id,asset_id,version,rendition_key,format,pixel_width,pixel_height,recorded_at,evidence_ref`. One record per asset/rendition, distinct ID/ref, approval <= observation <= cutoff. Format is exact supplied label, not validated from actual encoder; dimensions exact with no tolerance or conversion. Duplicate master/requirement or export, stale expected/observed version, missing, extra, wrong format/pixels or invalid date separately held/reported. Approved source without requirements reported; empty inventory cannot pass.
- Fixture A1 hero exact 1200×800, thumb missing; A2 detail stale V0, square 501 rather than500, wide PNG instead of jpeg, extra unexpected. A3 has no rendition requirement. No image processing, resizing, filtering or actual export.

## 3. Subtitle cue interval conflict audit

[Original process diagram](diagrams/subtitle_cue_interval_conflict_audit.svg)

Review interval metadata only, no caption text/audio/transcript. For one track/version and declared media length, model each cue as a half-open integer millisecond interval [start,end), 0 <= start < end <= declared media length. Adjacent cues sharing end/start are not overlaps. This checks interval geometry only, not actual media duration or synchronization.

```sh
python3 -B subtitle_cue_interval_conflict_audit.py samples/subtitle-tracks.csv samples/subtitle-cues.csv --as-of 2027-01-01T12:00Z
```

- Tracks: `track_id,version,media_duration_ms,snapshot_at,evidence_ref`, positive duration and exact cutoff.
- Cues: `cue_id,track_id,version,start_ms,end_ms,evidence_ref`, integer nonnegative timestamps, distinct cue IDs across input and refs, exact version. Duplicate, zero-length, reversed, out-of-bounds or invalid cue held; a missing/duplicated track or more than 1,000 cue records per track holds whole track rather than incomplete analysis. Empty declared track flagged no cue records.
- Calculates every conflicting pair among valid intervals using sweep of still-active intervals: overlap starts at later start, ends at earlier end. Nested, crossing and coincident intervals included. Output pairs can be large for dense data. Invalid cues excluded from valid pair math but track status remains held (and any valid overlapping pairs still reported). A clean set does not prove audio/video matching, transcription accuracy or platform compliance.
- Fixture T1 C1 1000–5000, nested C2 2000–3000, C3 2500–4000: 3 overlap pairs (1000,1500,500ms); C4 starts 5000, adjacent. T2 0–4000 and4000–8000 adjacent, no pair. T3 out-of-bounds, wrong version, zero duration held; T4 no records. No actual subtitle timing or soundtrack changed.

## 4. Subtitle localization strict one-to-one cue mapping coverage

[Original process diagram](diagrams/subtitle_localization_cue_mapping_coverage.svg)

Use explicitly versioned source/target cue **inventories** and a human-recorded strict one-to-one mapping, with source required flags. No translation, subtitle content or inference of equivalence. In workflows where deliberate split/merge mappings are legitimate, this strict v1 utility deliberately holds those for manual review, never claims support.

```sh
python3 -B subtitle_localization_cue_mapping_coverage.py samples/mapping-jobs.csv samples/mapping-source.csv samples/mapping-target.csv samples/cue-mappings.csv --as-of 2027-01-01T12:00Z
```

- Jobs: `job_id,source_track,source_version,target_track,target_version,snapshot_at,evidence_ref`; unique job declaration and exact snapshot.
- Source: `job_id,track_id,version,cue_id,required,evidence_ref` required `yes|no`; target: `job_id,track_id,version,cue_id,evidence_ref`. Inventory rows must match corresponding job track/version exactly and have distinct cue IDs per inventory/job, distinct refs. Invalid/duplicate inventory holds whole job and denominator unknown.
- Mapping: `mapping_id,job_id,source_version,source_cue,target_version,target_cue,mapped_at,evidence_ref`; same versions as job, distinct mapping ID/ref, mapped time <= cutoff. One source→one target with no duplicated edges, split or merge; unknown or unexpected source/target held. Source missing mapping reported, optional missing separate. Target without **valid** mapping (including conflicted target) remains orphan. Explicit mapping IDs for unknown source listed. Required coverage uses unique required source inventory count, not all source rows, target count or mapping records; zero required yields null and no full pass.
- Fixture J1 two required sources valid mapped with optional source unmapped, coverage1. J2 source split, target merge and stale mapping version held: 0/3 covered, all three targets orphaned. J3 no required source denominator null. Mapping presence is not translation, timing, media or language quality.

## 5. Print raster effective density threshold review

[Original process diagram](diagrams/print_raster_effective_density_check.svg)

Provide **effective** pixel width/height after any actual crop/selection and placed physical width/height in inches or millimeters, together with directional minimum PPI thresholds chosen by the user. The utility uses only entered metadata, not file inspection or a printer profile. It provides no universal print recommendation, acceptance or resizing.

```sh
python3 -B print_raster_effective_density_check.py samples/density-requirements.csv samples/density-placements.csv --as-of 2027-01-01T12:00Z
```

- Requirements: `placement_id,asset_id,version,min_ppi_x,min_ppi_y,snapshot_at,evidence_ref`, unique placement declaration and positive decimal thresholds. 
- Placements: `record_id,placement_id,asset_id,version,effective_px_width,effective_px_height,placed_width,placed_height,unit,recorded_at,evidence_ref`. Positive integer effective pixels, positive decimal placed widths/heights, same explicit unit `in|mm` on both axes, exact asset/version, date <= cutoff and unique record/ref. Zero/unknown physical span/pixels, other unit, mismatch, duplicate or missing held.
- Directional PPI = pixel count / physical inches. For mm, multiply pixel count by exact 25.4 then divide by mm span. Compare unrounded values by cross-multiplication with threshold; display at six decimals separately. Each axis independently checked, both thresholds needed to meet entered requirements. Do not infer original uncropped pixels, image clarity, resampling, quality, printer acceptance or compliance.
- Fixture P1 1200×600 pixels at4×2in =300×300 PPI, exactly meets entered threshold. P2 1180×900 px at101.6×76.2mm =295×300, horizontal below supplied threshold. P3 zero width held; P4 stale version, P5 unsupported cm, P6 missing. No media file read or transformed.

## 6. Print page trim and bleed margin reconciliation

[Original process diagram](diagrams/print_page_trim_bleed_margin_reconcile.svg)

Use explicit required trim dimensions and per-side minimum bleed margins that the user has independently obtained, with signed axis-aligned trim and bleed box coordinates from an observed record. Unit labels must be exactly the same; supported mm/in/pt, no conversion. Coordinates increase x to the right and y **upwards** (ymin bottom, ymax top), may be negative. Convert your source coordinates before entering if its y axis differs, do not guess. This evaluates trim/bleed **geometry** only; not artwork safe margins/live area, PDF/X, printer specifications or actual content/color acceptance.

```sh
python3 -B print_page_trim_bleed_margin_reconcile.py samples/page-requirements.csv samples/page-boxes.csv --as-of 2027-01-01T12:00Z
```

- Requirements: `page_id,version,unit,trim_width,trim_height,trim_tolerance,min_left,min_right,min_top,min_bottom,snapshot_at,evidence_ref`. Positive required trim dimensions, nonnegative exact dimension tolerance and per-side minima; snapshot cutoff.
- Observed boxes: `record_id,page_id,version,unit,trim_xmin,trim_ymin,trim_xmax,trim_ymax,bleed_xmin,bleed_ymin,bleed_xmax,bleed_ymax,recorded_at,evidence_ref`. Each box requires xmin < xmax and ymin < ymax. Unique IDs/ref, same version/unit, observed <= cutoff. Missing/inverted/duplicate boxes or wrong unit/version held, unexpected pages separate.
- Observed trim width=xmax−xmin, height=ymax−ymin. Compare absolute dimensional difference to entered tolerance inclusive (0 means exact). Signed bleed margins: left = trim xmin−bleed xmin, right = bleed xmax−trim xmax, top = bleed ymax−trim ymax, bottom = trim ymin−bleed ymin. Containment requires every signed margin ≥0 (dimension tolerance never masks geometry). Per-side deficit = max(0, entered minimum minus recorded signed margin). A negative margin means bleed box fails containment; e.g. -1 with min3 has deficit4. Both dimensions and containment and all minima must pass; independent flags allow multiple failures. Do not assume an included bleed box contains valid artwork.
- Fixture P1 trim100×200 and bleed [-3,-3,103,203], all four margins3. P2 offset trim [10,20,110,220], bleed [8,21,112,224]: margins2,2,4,-1 and deficits1,1,0,4, fails containment. P3 observed width101 vs100 (tolerance0) fails dimensional check despite adequate margins. P4 version held; P5 missing. No actual files edited or sent.

All six tools are independent scoped CSV representations; do not assume cross-format schema compatibility or live integrations. Original workflow diagrams and fictional examples only. No copyrighted source materials used, no actual images, media or document contents accessed.
