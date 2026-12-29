"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'quilt-block-grid-checkerboard-parity-audit': ('quilt_block_grid_checkerboard_parity_audit', ['quilt-block-grid-checkerboard-parity-audit.authorities.csv', 'quilt-block-grid-checkerboard-parity-audit.records.csv']), 'quilt-sashing-segment-cornerstone-count-audit': ('quilt_sashing_segment_cornerstone_count_audit', ['quilt-sashing-segment-cornerstone-count-audit.authorities.csv', 'quilt-sashing-segment-cornerstone-count-audit.records.csv']), 'quilt-sequential-border-dimension-provenance': ('quilt_sequential_border_dimension_provenance', ['quilt-sequential-border-dimension-provenance.authorities.csv', 'quilt-sequential-border-dimension-provenance.records.csv']), 'quilt-backing-panel-join-overlap-axis-audit': ('quilt_backing_panel_join_overlap_axis_audit', ['quilt-backing-panel-join-overlap-axis-audit.authorities.csv', 'quilt-backing-panel-join-overlap-axis-audit.records.csv']), 'quilt-binding-closed-loop-join-length-reconcile': ('quilt_binding_closed_loop_join_length_reconcile', ['quilt-binding-closed-loop-join-length-reconcile.authorities.csv', 'quilt-binding-closed-loop-join-length-reconcile.records.csv']), 'quilt-precut-bundle-integer-yield-reconcile': ('quilt_precut_bundle_integer_yield_reconcile', ['quilt-precut-bundle-integer-yield-reconcile.authorities.csv', 'quilt-precut-bundle-integer-yield-reconcile.records.csv'])}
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
    def test_checkerboard(self):
        s="quilt-block-grid-checkerboard-parity-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_a="8",claimed_b="7"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["total"]),("held",15))
        r=changed(s,1,lambda d:d[0].update(first="A",claimed_a="8",claimed_b="7"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(rows="2",columns="5",claimed_a="5",claimed_b="5"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(rows="1",columns="1",claimed_a="0",claimed_b="1"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(rows="0"),lambda d:d[0].update(columns="101"),lambda d:d[0].update(first="C"),lambda d:d[0].update(claimed_a=""),lambda d:d[0].update(unit="mm")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_sashing(self):
        s="quilt-sashing-segment-cornerstone-count-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_horizontal="9",claimed_vertical="8"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["cornerstones"]),("held",6))
        r=changed(s,1,lambda d:d[0].update(rows="1",columns="4",claimed_horizontal="0",claimed_vertical="3",claimed_cornerstones="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(rows="4",columns="1",claimed_horizontal="3",claimed_vertical="0",claimed_cornerstones="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(rows="1",columns="1",claimed_horizontal="0",claimed_vertical="0",claimed_cornerstones="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(rows="0"),lambda d:d[0].update(columns="101"),lambda d:d[0].update(claimed_cornerstones=""),lambda d:d[0].update(unit="mm")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_border(self):
        s="quilt-sequential-border-dimension-provenance"
        r=changed(s,1,lambda d:d[0].update(claimed_w="1031"))["scopes"][0]
        self.assertEqual((r["status"],[x["matches"] for x in r["result"]["tiers"]],r["result"]["final_width_mm"]),("held",[False,True],1050))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[1].update(left="0",right="0",top="0",bottom="0",claimed_w="1030",claimed_h="870"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(tier="1"),lambda d:d[1].update(left="-1"),lambda d:d[1].update(unit="cm"),lambda d:d[1].update(claimed_h="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(base_w="0"))["scopes"][0]["result"])
    def test_panel(self):
        s="quilt-backing-panel-join-overlap-axis-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_w="1200"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["target_both_axes"]),("held",True))
        r=changed(s,0,lambda d:d[0].update(target_h="901"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["claim_matches"],r["result"]["height_surplus_mm"]),("held",True,-1))
        r=changed(s,0,lambda d:d[0].update(overlap_one="0",overlap_two="0",claimed_w="1200"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(overlap_one="400"),lambda d:d[0].update(overlap_one="200",overlap_two="200"),lambda d:d[0].update(target_w="0")]:
            self.assertIsNone(changed(s,0,mutation)["scopes"][0]["result"])
        for mutation in [lambda d:d[1].update(position="1"),lambda d:d[1].update(panel_h="0"),lambda d:d[1].update(unit="cm")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_binding(self):
        s="quilt-binding-closed-loop-join-length-reconcile"
        r=changed(s,1,lambda d:d[0].update(claimed_closed_net="1015"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["closed_net_mm"]),("held",1000))
        r=changed(s,1,lambda d:d[0].update(chart_w="301"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["surplus_mm"]),("held",-2))
        r=changed(s,1,lambda d:d[0].update(loss_per_join="0",claimed_closed_net="1075"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["surplus_mm"]),("aligned",75))
        r=changed(s,1,lambda d:d[0].update(segment_count="1",segment_length="1015",claimed_closed_net="1000"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["open_join_count"]),("aligned",0))
        for mutation in [lambda d:d[0].update(segment_count="0"),lambda d:d[0].update(loss_per_join="216"),lambda d:d[0].update(segment_length=""),lambda d:d[0].update(unit="cm")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_bundle(self):
        s="quilt-precut-bundle-integer-yield-reconcile"
        r=changed(s,0,lambda d:d[0].update(target_bundles="4"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["claims_match"],r["result"]["target_shortfall"]),("held",True,1))
        r=changed(s,0,lambda d:d[0].update(claimed_capacity="4"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["bundle_capacity"]),("held",3))
        r=changed(s,1,lambda d:d[0].update(claimed_leftover="4"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["claims_match"]),("held",False))
        r=changed(s,1,lambda d:d[1].update(stock="0",claimed_leftover="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["bundle_capacity"]),("held",0))
        r=changed(s,0,lambda d:d[0].update(target_bundles="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(component="C2"),lambda d:d[0].update(per_bundle="0"),lambda d:d[0].update(stock=""),lambda d:d[0].update(unit="mm")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_inventory(self):
        for s in SPECS:
            for mutation in [lambda d:d[0].update(admin=""),lambda d:d[0].update(complete="no"),lambda d:d[0].update(expected="0")]:
                self.assertEqual(changed(s,0,mutation)["scopes"][0]["status"],"held")
            r=changed(s,1,lambda d:d[0].update(scope=""))
            self.assertFalse(r["summary"]["all_aligned"])
            self.assertTrue(any(x["scope"]=="" and x["status"]=="held" for x in r["scopes"]))
            self.assertEqual(changed(s,1,lambda d:d.append({k:"" for k in d[0]})),json.loads((ROOT/"samples"/(s+".expected.json")).read_text()))
if __name__=="__main__":unittest.main()
