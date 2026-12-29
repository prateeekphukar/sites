"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'parcel-outer-axis-grid-volume-claim-audit': ('parcel_outer_axis_grid_volume_claim_audit', ['parcel-outer-axis-grid-volume-claim-audit.authorities.csv', 'parcel-outer-axis-grid-volume-claim-audit.records.csv']), 'parcel-piece-vs-group-max-claim-audit': ('parcel_piece_vs_group_max_claim_audit', ['parcel-piece-vs-group-max-claim-audit.authorities.csv', 'parcel-piece-vs-group-max-claim-audit.records.csv']), 'parcel-sorted-axis-length-girth-audit': ('parcel_sorted_axis_length_girth_audit', ['parcel-sorted-axis-length-girth-audit.authorities.csv', 'parcel-sorted-axis-length-girth-audit.records.csv']), 'parcel-volume-interval-threshold-audit': ('parcel_volume_interval_threshold_audit', ['parcel-volume-interval-threshold-audit.authorities.csv', 'parcel-volume-interval-threshold-audit.records.csv']), 'parcel-parent-child-gross-aggregation-audit': ('parcel_parent_child_gross_aggregation_audit', ['parcel-parent-child-gross-aggregation-audit.authorities.csv', 'parcel-parent-child-gross-aggregation-audit.records.csv']), 'parcel-sorted-snapshot-axis-delta-audit': ('parcel_sorted_snapshot_axis_delta_audit', ['parcel-sorted-snapshot-axis-delta-audit.authorities.csv', 'parcel-sorted-snapshot-axis-delta-audit.records.csv'])}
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
    def test_grid(self):
        s="parcel-outer-axis-grid-volume-claim-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_grid_volume="6130400",claimed_delta="3"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["grid_volume"]),("held",6930000))
        r=changed(s,1,lambda d:d[0].update(step="1",claimed_grid_volume="6130397",claimed_delta="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(axis_a="110",axis_b="210",axis_c="300",claimed_raw_volume="6930000",claimed_delta="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(axis_a="0"),lambda d:d[0].update(axis_b="10001"),lambda d:d[0].update(step="0"),lambda d:d[0].update(step="1001"),lambda d:d[0].update(claimed_delta=""),lambda d:d[0].update(unit="cm")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_piece(self):
        s="parcel-piece-vs-group-max-claim-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_piece="12",claimed_gap="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["piece_max_sum"]),("held",17))
        r=changed(s,1,lambda d:d[1].update(actual="9",proxy="2"))["scopes"][0]
        self.assertEqual((r["result"]["piece_max_sum"],r["result"]["group_max"],r["result"]["gap"]),(17,17,0))
        r=changed(s,1,lambda d:[x.update(actual="0",proxy="0") for x in d])["scopes"][0]
        self.assertEqual(r["result"]["gap"],0)
        for mutation in [lambda d:d[1].update(parcel="A"),lambda d:d[1].update(actual=""),lambda d:d[1].update(proxy="-1"),lambda d:d[1].update(unit="V"),lambda d:d[1].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_girth(self):
        s="parcel-sorted-axis-length-girth-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_longest="210",claimed_girth="800",claimed_total="1010"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["longest"]),("held",300))
        r=changed(s,1,lambda d:d[0].update(axis_a="300",axis_b="210",axis_c="100"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(axis_a="300",axis_b="300",axis_c="300",claimed_longest="300",claimed_girth="1200",claimed_total="1500"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(axis_a="0"),lambda d:d[0].update(axis_b="10001"),lambda d:d[0].update(axis_c="1.5"),lambda d:d[0].update(claimed_total=""),lambda d:d[0].update(unit="cm")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_interval(self):
        s="parcel-volume-interval-threshold-audit"
        r=changed(s,0,lambda d:d[0].update(threshold="300",claimed_class="STRADDLES"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,0,lambda d:d[0].update(threshold="301",claimed_class="BELOW"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,0,lambda d:d[0].update(threshold="100",claimed_class="AT_OR_ABOVE"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,0,lambda d:d[0].update(claimed_class="AT_OR_ABOVE"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["classification"]),("held","STRADDLES"))
        for mutation in [lambda d:d[0].update(low_a="0"),lambda d:d[0].update(high_b="9"),lambda d:d[0].update(high_c="10001"),lambda d:d[0].update(low_c="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(threshold="0"))["scopes"][0]["result"])
    def test_parent(self):
        s="parcel-parent-child-gross-aggregation-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_parent_total="3000",claimed_double_count="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["parent_total"]),("held",1800))
        r=changed(s,1,lambda d:(d[2].update(parent_link="P2"),d[4].update(parent_link="P1")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["residual_a"],r["result"]["residual_b"],r["result"]["parent_total"]),("held",400,200,1800))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[2].update(parent_link="P3"),lambda d:d[2].update(parent_link="P2"),lambda d:d[2].update(mass="701"),lambda d:d[2].update(item="P1"),lambda d:d[2].update(mass="0"),lambda d:d[2].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_snapshot(self):
        s="parcel-sorted-snapshot-axis-delta-audit"
        r=changed(s,0,lambda d:d[0].update(tolerance="1",claimed_within="no"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["within_tolerance"]),("held",False))
        r=changed(s,0,lambda d:d[0].update(claimed_delta_a="202",claimed_max="202"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["max_delta"]),("held",2))
        r=changed(s,1,lambda d:d[1].update(axis_a="101",axis_b="302",axis_c="199"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(snapshot="S1"),lambda d:d[1].update(snapshot="X"),lambda d:d[1].update(unit="cm"),lambda d:d[1].update(axis_a="0"),lambda d:d[1].update(axis_b=""),lambda d:d[1].update(evidence="receipt-R1")]:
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
