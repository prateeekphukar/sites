"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'digital-package-portable-path-collision-audit': ('digital_package_portable_path_collision_audit', ['digital-package-portable-path-collision-audit.releases.csv', 'digital-package-portable-path-collision-audit.records.csv']), 'digital-package-measured-attachment-byte-budget': ('digital_package_measured_attachment_byte_budget', ['digital-package-measured-attachment-byte-budget.editions.csv', 'digital-package-measured-attachment-byte-budget.required.csv', 'digital-package-measured-attachment-byte-budget.observations.csv']), 'digital-edition-logical-item-format-count-reconcile': ('digital_edition_logical_item_format_count_reconcile', ['digital-edition-logical-item-format-count-reconcile.editions.csv', 'digital-edition-logical-item-format-count-reconcile.items.csv', 'digital-edition-logical-item-format-count-reconcile.formats.csv', 'digital-edition-logical-item-format-count-reconcile.deliveries.csv']), 'digital-workbook-blank-demo-role-parity-audit': ('digital_workbook_blank_demo_role_parity_audit', ['digital-workbook-blank-demo-role-parity-audit.required.csv', 'digital-workbook-blank-demo-role-parity-audit.blank.csv', 'digital-workbook-blank-demo-role-parity-audit.demo.csv']), 'digital-package-start-node-reachability-audit': ('digital_package_start_node_reachability_audit', ['digital-package-start-node-reachability-audit.graphs.csv', 'digital-package-start-node-reachability-audit.nodes.csv', 'digital-package-start-node-reachability-audit.edges.csv']), 'digital-buyer-same-route-capability-conjunction': ('digital_buyer_same_route_capability_conjunction', ['digital-buyer-same-route-capability-conjunction.scenarios.csv', 'digital-buyer-same-route-capability-conjunction.capabilities.csv', 'digital-buyer-same-route-capability-conjunction.routes.csv', 'digital-buyer-same-route-capability-conjunction.observations.csv'])}
def invoke(slug,paths=None,cutoff=NOW):
    stem,files=SPECS[slug]
    return subprocess.run([sys.executable,str(ROOT/(stem+".py")),*map(str,paths or [ROOT/"samples"/f for f in files]),"--as-of",cutoff],capture_output=True,text=True)
def changed(slug,index,fn):
    _,files=SPECS[slug]
    with tempfile.TemporaryDirectory() as td:
        paths=[ROOT/"samples"/f for f in files];src=paths[index]
        with src.open(newline="") as f:
            reader=csv.DictReader(f);headers=reader.fieldnames;data=list(reader)
        fn(data);dest=Path(td)/src.name
        with dest.open("w",newline="") as f:
            w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(data)
        paths[index]=dest;r=invoke(slug,paths)
        assert r.returncode==0,r.stderr
        return json.loads(r.stdout)
class TestUtilities(unittest.TestCase):
    def test_all_exact_cli(self):
        for slug in SPECS:
            with self.subTest(slug=slug):
                r=invoke(slug);self.assertEqual(r.returncode,0,r.stderr)
                self.assertEqual(json.loads(r.stdout),json.loads((ROOT/"samples"/(slug+".expected.json")).read_text()))
    def test_cutoff_and_schema(self):
        for slug in SPECS:
            with self.subTest(slug=slug):
                self.assertEqual(invoke(slug,cutoff="2027-01-01T12:00:00").returncode,2)
                with tempfile.TemporaryDirectory() as td:
                    bad=Path(td)/"bad.csv";bad.write_text("wrong,wrong\n1,2\n")
                    paths=[ROOT/"samples"/f for f in SPECS[slug][1]];paths[0]=bad
                    self.assertEqual(invoke(slug,paths).returncode,2)
    def test_paths(self):
        slug="digital-package-portable-path-collision-audit"
        v=changed(slug,1,lambda d:d[1].update(relative_path="docs/guide2.pdf"));self.assertEqual(v["releases"][0]["duplicate_destinations"],0);self.assertEqual(v["releases"][0]["canonical_destinations"],5)
        v=changed(slug,1,lambda d:d[3].update(relative_path="README2/Guide.pdf"));self.assertEqual(v["releases"][0]["prefix_pairs"],[])
        for bad in ["/absolute.txt","A/../B.txt","A//B.txt","A/PRN.log","A/a b.txt","A/.hidden","A/tail.","a/b/c/d/e","A"+chr(92)+"B"]:
            v=changed(slug,1,lambda d:d[0].update(relative_path=bad));self.assertEqual(v["releases"][0]["records"][0]["status"],"hold_invalid_path")
        v=changed(slug,1,lambda d:d.append(d[0].copy()));self.assertEqual(v["releases"][0]["records"][0]["status"],"hold_duplicate_record")
        v=changed(slug,0,lambda d:d[0].update(release_admin=""));self.assertEqual(v["releases"][0]["expected_records"],6);self.assertIsNone(v["releases"][0]["canonical_destinations"])
    def test_bytes(self):
        slug="digital-package-measured-attachment-byte-budget"
        v=changed(slug,2,lambda d:d[0].update(packed_bytes="10"));self.assertEqual(v["editions"][0]["status"],"within_declared_budgets");self.assertEqual(v["editions"][0]["packed_total_bytes"],16)
        v=changed(slug,0,lambda d:d[0].update(max_attachment_count="1"));self.assertFalse(v["editions"][0]["count_gate"])
        v=changed(slug,0,lambda d:d[0].update(max_total_bytes="17"));self.assertFalse(v["editions"][0]["total_gate"])
        for fn in [lambda d:d[0].update(packed_bytes=""),lambda d:d[0].update(packed_bytes="-1"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(version="v9")]:
            v=changed(slug,2,fn);self.assertIsNone(v["editions"][0]["packed_total_bytes"])
        v=changed(slug,1,lambda d:d[0].update(slot_admin=""));self.assertEqual(v["editions"][0]["known_required_slots"],2);self.assertEqual(v["editions"][0]["measured_slots"],1)
        v=changed(slug,2,lambda d:d[0].update(packed_bytes="0"));self.assertEqual(v["editions"][0]["slots"][0]["packed_minus_raw"],-15)
    def test_matrix(self):
        slug="digital-edition-logical-item-format-count-reconcile"
        v=changed(slug,3,lambda d:d[1].update(base_item="ITEM-B",format="XLSX"));self.assertEqual(v["editions"][0]["raw_delivered_file_rows"],4);self.assertEqual(v["editions"][0]["complete_logical_items"],2);self.assertFalse(v["editions"][0]["claim_matches_declared"]);self.assertEqual(v["editions"][0]["status"],"hold_claim_or_matrix")
        v=changed(slug,0,lambda d:d[0].update(claimed_item_count="2"));self.assertTrue(v["editions"][0]["claim_matches_declared"]);self.assertEqual(v["editions"][0]["complete_logical_items"],0);self.assertEqual(v["editions"][0]["status"],"hold_claim_or_matrix")
        v=changed(slug,3,lambda d:d[4].update(file_id=d[5]["file_id"]));self.assertEqual(v["editions"][1]["complete_logical_items"],1)
        v=changed(slug,3,lambda d:d[4].update(format="EXTRA"));self.assertEqual(v["editions"][1]["complete_logical_items"],1)
        v=changed(slug,1,lambda d:d[2].update(item_admin=""));self.assertEqual(v["editions"][1]["declared_items"],2);self.assertEqual(v["editions"][1]["complete_logical_items"],1)
        v=changed(slug,2,lambda d:d[4].update(format_admin=""));self.assertEqual(v["editions"][1]["required_pairs_known"],3);self.assertEqual(v["editions"][1]["exact_once_pairs"],2)
        v=changed(slug,3,lambda d:d[4].update(revision="v9"));self.assertEqual(v["editions"][1]["exact_once_pairs"],2)
    def test_parity(self):
        slug="digital-workbook-blank-demo-role-parity-audit"
        v=changed(slug,1,lambda d:d[0].update(state="EMPTY"));self.assertEqual(v["fields"][0]["status"],"matched_pair");self.assertEqual(v["matched_pairs"],3)
        v=changed(slug,2,lambda d:d[1].update(token="TOKEN-A"));self.assertEqual(v["fields"][1]["status"],"matched_pair");self.assertEqual(v["matched_pairs"],3)
        v=changed(slug,2,lambda d:d[2].update(state="EMPTY"));self.assertEqual(v["fields"][2]["status"],"matched_pair")
        v=changed(slug,2,lambda d:d[2].update(role="FORMULA"));self.assertEqual(v["matched_pairs"],1)
        v=changed(slug,2,lambda d:d[2].update(observation_id="B3"));self.assertEqual(v["matched_pairs"],1)
        v=changed(slug,2,lambda d:d.pop(3));self.assertEqual(v["fields"][3]["status"],"missing_pair_record")
        v=changed(slug,0,lambda d:d[3].update(baseline_admin=""));self.assertEqual(v["required"],5);self.assertEqual(v["matched_pairs"],1)
        v=changed(slug,1,lambda d:d[2].update(state="SAMPLE"));self.assertEqual(v["fields"][2]["status"],"hold_blank_sample_leak")
    def test_graph(self):
        slug="digital-package-start-node-reachability-audit"
        # Old raw-BFS pass in REL2: adding only guide-to-B fixes ordered checkpoint coverage.
        v=changed(slug,2,lambda d:d.append({**d[4],"from_node":"C","to_node":"B","edge_id":"E99","evidence":"e99"}));self.assertEqual(v["graphs"][1]["reachable_required"],2);self.assertEqual(v["graphs"][1]["via_checkpoint_required"],2);self.assertEqual(v["graphs"][1]["bypass_reachable_required"],1);self.assertEqual(v["graphs"][1]["status"],"documented_checkpoint_reachability")
        v=changed(slug,2,lambda d:d.append({**d[0],"from_node":"B","to_node":"C","edge_id":"E99","evidence":"e99"}));self.assertEqual(v["graphs"][0]["reachable_required"],2);self.assertEqual(v["graphs"][0]["via_checkpoint_required"],1);self.assertEqual(v["graphs"][0]["status"],"hold_graph_or_checkpoint")
        v=changed(slug,2,lambda d:d.append(d[4].copy()));self.assertEqual(v["graphs"][1]["via_checkpoint_required"],0)
        v=changed(slug,2,lambda d:d[4].update(to_node="UNKNOWN"));self.assertFalse(v["graphs"][1]["checkpoint_reachable"])
        v=changed(slug,1,lambda d:d[5].update(node_admin=""));self.assertEqual(v["graphs"][1]["required_nodes"],2);self.assertEqual(v["graphs"][1]["reachable_required"],1)
        v=changed(slug,0,lambda d:d[1].update(checkpoint_node="A"));self.assertIsNone(v["graphs"][1]["via_checkpoint_required"])
        v=changed(slug,0,lambda d:d[1].update(checkpoint_node="B"));self.assertIsNone(v["graphs"][1]["via_checkpoint_required"])
        v=changed(slug,2,lambda d:d[5].update(observed_at="2027-01-01T08:59:59+00:00"));self.assertEqual(v["graphs"][1]["via_checkpoint_required"],0)
    def test_routes(self):
        slug="digital-buyer-same-route-capability-conjunction"
        v=changed(slug,3,lambda d:d[5].update(state="SUPPORTED"));self.assertEqual(v["scenarios"][0]["union_supported_count"],3);self.assertEqual(v["scenarios"][0]["eligible_routes"],1)
        v=changed(slug,3,lambda d:d[5].update(state="UNKNOWN"));self.assertEqual(v["scenarios"][0]["routes"][1]["unknown"],1);self.assertEqual(v["scenarios"][0]["eligible_routes"],0)
        v=changed(slug,3,lambda d:d.pop(5));self.assertEqual(v["scenarios"][0]["routes"][1]["missing"],1)
        v=changed(slug,3,lambda d:d.append(d[6].copy()));self.assertEqual(v["scenarios"][1]["eligible_routes"],0)
        v=changed(slug,3,lambda d:d[6].update(capability="EXTRA"));self.assertEqual(v["scenarios"][1]["eligible_routes"],0);self.assertEqual(v["scenarios"][1]["routes"][0]["held"],1)
        v=changed(slug,1,lambda d:d[0].update(capability_admin=""));self.assertEqual(v["scenarios"][0]["required_capabilities_known"],3);self.assertIsNone(v["scenarios"][0]["eligible_routes"])
        v=changed(slug,2,lambda d:d[2].update(route_admin=""));self.assertEqual(v["scenarios"][1]["expected_routes_known"],1);self.assertIsNone(v["scenarios"][1]["eligible_routes"])
        v=changed(slug,3,lambda d:d[6].update(observed_at="2027-01-01T08:59:59+00:00"));self.assertEqual(v["scenarios"][1]["eligible_routes"],0)
if __name__=="__main__":unittest.main()
