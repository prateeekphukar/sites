# Peedeefff | Batch 28 — Python evidence utilities

Six standalone Python 3.10+ utilities; entirely offline, standard library, read only supplied CSV and write JSON to stdout. All paths, bytes, tokens, node/route aliases, IDs and evidence are fictional metadata only. Never construct or open a supplied path, scan/extract/compress actual files, read actual cells or formulas, fetch URLs, navigate, upload/download, access permissions/accounts, validate security/compliance/licensing or software compatibility, actual buyer claims or customer records. Evidence timestamps/cutoff require explicit timezone; cutoff inclusive. IDs case-sensitive after field-edge trim except explicit portable path canonical ASCII lowercase. Wholly blank input rows ignored; populated missing logical key held; known required denominator stays for missing admin. Number fields strict integer, bounds as described, zero valid where nonnegative; blank never zero. Ratios as strings rounded six decimal places, zero denominator null. Invalid CSV structure/cutoff returns exit 2; held JSON results exit 0 not certification.

Run from this directory: python -m unittest -v test_utilities.py.

## Digital Package Portable Path Collision Audit

Fictional relative path strings only, complete explicit list up to 500 records. Conservative 1–4 slash-separated ASCII alphanumeric/underscore/hyphen/dot components, no leading/trailing dot, blank/whitespace, absolute or unsupported separators, DOS reserved base aliases even with extension. Canonical ASCII lowercase, duplicate full path and whole-component prefix conflicts. String review only, not OS or security validation; never constructs, opens, scans or extracts a path.

Input CSV columns:

- digital-package-portable-path-collision-audit.releases.csv: release version expected_records complete_inventory release_admin evidence_from snapshot_at evidence

- digital-package-portable-path-collision-audit.records.csv: release version file_id relative_path record_admin observed_at evidence

Example: python digital_package_portable_path_collision_audit.py samples/digital-package-portable-path-collision-audit.releases.csv samples/digital-package-portable-path-collision-audit.records.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/digital-package-portable-path-collision-audit.expected.json. Workflow diagram: diagrams/digital-package-portable-path-collision-audit.svg.

## Digital Package Measured Attachment Byte Budget

Fictional exact release/edition/version and declared attachment slots up to 500. Raw estimate required in v1 and independent measured packed bytes nonnegative integers; delta observed packed minus raw may be positive/negative. Three simultaneous user-supplied count/per-slot/total gates and headrooms after complete exact inventory. Individual over-budget slot still held if total fits. No compression, size prediction, file access, upload or platform limit certification.

Input CSV columns:

- digital-package-measured-attachment-byte-budget.editions.csv: release edition version expected_slots max_attachment_count max_per_bytes max_total_bytes complete_manifest edition_admin evidence_from snapshot_at evidence

- digital-package-measured-attachment-byte-budget.required.csv: release edition version slot raw_bytes slot_admin snapshot_at evidence

- digital-package-measured-attachment-byte-budget.observations.csv: release edition version slot packed_bytes measurement_id observed_at evidence

Example: python digital_package_measured_attachment_byte_budget.py samples/digital-package-measured-attachment-byte-budget.editions.csv samples/digital-package-measured-attachment-byte-budget.required.csv samples/digital-package-measured-attachment-byte-budget.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/digital-package-measured-attachment-byte-budget.expected.json. Workflow diagram: diagrams/digital-package-measured-attachment-byte-budget.svg.

## Digital Edition Logical Item Format Count Reconcile

Fictional logical edition, explicit independent base-item inventory and declared per-item format count, exact required base×format matrix and independent delivered file-ID records. Claimed logical count compared to declared distinct bases, raw file rows separate from exact-once pairs and fully complete bases. Duplicate format never substitutes missing format even if raw count matches; unknown extras held. No actual files, format validation, license or marketing claims.

Input CSV columns:

- digital-edition-logical-item-format-count-reconcile.editions.csv: edition revision claimed_item_count complete_inventory edition_admin evidence_from snapshot_at evidence

- digital-edition-logical-item-format-count-reconcile.items.csv: edition revision base_item required_format_count item_admin snapshot_at evidence

- digital-edition-logical-item-format-count-reconcile.formats.csv: edition revision base_item format format_admin snapshot_at evidence

- digital-edition-logical-item-format-count-reconcile.deliveries.csv: edition revision base_item format file_id observed_at evidence

Example: python digital_edition_logical_item_format_count_reconcile.py samples/digital-edition-logical-item-format-count-reconcile.editions.csv samples/digital-edition-logical-item-format-count-reconcile.items.csv samples/digital-edition-logical-item-format-count-reconcile.formats.csv samples/digital-edition-logical-item-format-count-reconcile.deliveries.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/digital-edition-logical-item-format-count-reconcile.expected.json. Workflow diagram: diagrams/digital-edition-logical-item-format-count-reconcile.svg.

## Digital Workbook Blank Demo Role Parity Audit

Fictional worksheet/field role metadata only. INPUT_EMPTY blank EMPTY; demo EMPTY or SAMPLE. INPUT_SAMPLE blank EMPTY and demo SAMPLE. Opaque structural token required by this v1 profile for FIXED/LABEL/FORMULA and must match declared role/state/token exactly in both; input tokens blank. Independent blank/demo IDs and evidence. Explicit blank sample leak differs from structural parity mismatch. No actual workbook, cells, formulas, text/hash reading or compatibility/security claims.

Input CSV columns:

- digital-workbook-blank-demo-role-parity-audit.required.csv: release version worksheet field role expected_token baseline_admin evidence_from snapshot_at evidence

- digital-workbook-blank-demo-role-parity-audit.blank.csv: release version worksheet field role state token observation_id observed_at evidence

- digital-workbook-blank-demo-role-parity-audit.demo.csv: release version worksheet field role state token observation_id observed_at evidence

Example: python digital_workbook_blank_demo_role_parity_audit.py samples/digital-workbook-blank-demo-role-parity-audit.required.csv samples/digital-workbook-blank-demo-role-parity-audit.blank.csv samples/digital-workbook-blank-demo-role-parity-audit.demo.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/digital-workbook-blank-demo-role-parity-audit.expected.json. Workflow diagram: diagrams/digital-workbook-blank-demo-role-parity-audit.svg.

## Digital Package Start Node Reachability Audit

Fictional directed graph metadata only. 3–50 distinct nodes (start, mandatory distinct checkpoint, at least one required target), <=2500 edge rows. Finite BFS gives direct raw hops, minimum hops through explicitly supplied checkpoint, and diagnostic bypass hops in graph excluding checkpoint; hold required targets lacking checkpoint route even raw endpoints reachable. A direct bypass can coexist with a valid through-guide route. Cycle membership and disconnected cycles reported separately, not automatic failure. No actual links, paths, navigation, security/access claim.

Input CSV columns:

- digital-package-start-node-reachability-audit.graphs.csv: release version start_node checkpoint_node expected_nodes complete_node_inventory graph_admin evidence_from snapshot_at evidence

- digital-package-start-node-reachability-audit.nodes.csv: release version node required node_admin snapshot_at evidence

- digital-package-start-node-reachability-audit.edges.csv: release version from_node to_node edge_id observed_at evidence

Example: python digital_package_start_node_reachability_audit.py samples/digital-package-start-node-reachability-audit.graphs.csv samples/digital-package-start-node-reachability-audit.nodes.csv samples/digital-package-start-node-reachability-audit.edges.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/digital-package-start-node-reachability-audit.expected.json. Workflow diagram: diagrams/digital-package-start-node-reachability-audit.svg.

## Digital Buyer Same Route Capability Conjunction

Fictional release/scenario, complete required opaque capability inventory and expected alternative route list (each 1..50). Unique exact per-route/per-capability status evidence, supported/unsupported/unknown/missing distinct; eligibility is AND across all required capabilities within a single route, alternatives OR, union diagnostic alone not eligible. No software/account compatibility, access/licensing claims, external services or real buyer records.

Input CSV columns:

- digital-buyer-same-route-capability-conjunction.scenarios.csv: release scenario version expected_capabilities expected_routes complete_inventory scenario_admin evidence_from snapshot_at evidence

- digital-buyer-same-route-capability-conjunction.capabilities.csv: release scenario version capability capability_admin snapshot_at evidence

- digital-buyer-same-route-capability-conjunction.routes.csv: release scenario version route route_admin snapshot_at evidence

- digital-buyer-same-route-capability-conjunction.observations.csv: release scenario version route capability state observation_id observed_at evidence

Example: python digital_buyer_same_route_capability_conjunction.py samples/digital-buyer-same-route-capability-conjunction.scenarios.csv samples/digital-buyer-same-route-capability-conjunction.capabilities.csv samples/digital-buyer-same-route-capability-conjunction.routes.csv samples/digital-buyer-same-route-capability-conjunction.observations.csv --as-of 2027-01-01T12:00:00+00:00

Compare with samples/digital-buyer-same-route-capability-conjunction.expected.json. Workflow diagram: diagrams/digital-buyer-same-route-capability-conjunction.svg.
