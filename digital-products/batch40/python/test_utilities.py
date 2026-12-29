"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'label-mixed-orientation-row-strip-bound-audit': ('label_mixed_orientation_row_strip_bound_audit', ['label-mixed-orientation-row-strip-bound-audit.authorities.csv', 'label-mixed-orientation-row-strip-bound-audit.records.csv']), 'label-staggered-circle-pitch-clearance-count-audit': ('label_staggered_circle_pitch_clearance_count_audit', ['label-staggered-circle-pitch-clearance-count-audit.authorities.csv', 'label-staggered-circle-pitch-clearance-count-audit.records.csv']), 'label-two-axis-reference-scale-anisotropy-audit': ('label_two_axis_reference_scale_anisotropy_audit', ['label-two-axis-reference-scale-anisotropy-audit.authorities.csv', 'label-two-axis-reference-scale-anisotropy-audit.records.csv']), 'label-two-rectangle-overlap-union-area-audit': ('label_two_rectangle_overlap_union_area_audit', ['label-two-rectangle-overlap-union-area-audit.authorities.csv', 'label-two-rectangle-overlap-union-area-audit.records.csv']), 'label-two-anchor-translation-consistency-audit': ('label_two_anchor_translation_consistency_audit', ['label-two-anchor-translation-consistency-audit.authorities.csv', 'label-two-anchor-translation-consistency-audit.records.csv']), 'label-clockwise-quarter-turn-rectangle-coordinate-audit': ('label_clockwise_quarter_turn_rectangle_coordinate_audit', ['label-clockwise-quarter-turn-rectangle-coordinate-audit.authorities.csv', 'label-clockwise-quarter-turn-rectangle-coordinate-audit.records.csv'])}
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
    def test_strip(self):
        s="label-mixed-orientation-row-strip-bound-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_i="2",claimed_j="0",claimed_total="2"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["total"]),("held",3))
        r=changed(s,1,lambda d:d[0].update(W="20",claimed_normal="0",claimed_rotated="0",claimed_i="0",claimed_j="0",claimed_total="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(W="10",H="100",width="10",height="10"))["scopes"][0]
        self.assertEqual((r["result"]["normal"],r["result"]["rotated"],r["result"]["i"],r["result"]["j"],r["result"]["total"]),(6,6,4,6,10))
        for mutation in [lambda d:d[0].update(W="0"),lambda d:d[0].update(width="10001"),lambda d:d[0].update(gap="1001"),lambda d:d[0].update(claimed_i=""),lambda d:d[0].update(unit="cm")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_circle(self):
        s="label-staggered-circle-pitch-clearance-count-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_total="25"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["total"]),("held",23))
        r=changed(s,1,lambda d:d[0].update(W="19",claimed_a="0",claimed_b="0",claimed_total="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(H="19",claimed_rows="0",claimed_total="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(horizontal_pitch="19"),lambda d:d[0].update(vertical_pitch="17"),lambda d:d[0].update(offset="20"),lambda d:d[0].update(diameter="0"),lambda d:d[0].update(gap="1"),lambda d:d[0].update(claimed_rows="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_anisotropy(self):
        s="label-two-axis-reference-scale-anisotropy-audit"
        r=changed(s,0,lambda d:d[0].update(tolerance_bps="199",claimed_within="no"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["within"]),("held",False))
        r=changed(s,0,lambda d:d[0].update(claimed_cross="199"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["cross"]),("held",200))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(reference="RefX"),lambda d:d[1].update(axis="X"),lambda d:d[1].update(target="0"),lambda d:d[1].update(observed=""),lambda d:d[1].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(tolerance_bps="10001"))["scopes"][0]["result"])
    def test_union(self):
        s="label-two-rectangle-overlap-union-area-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_overlap="0",claimed_union="3200",claimed_uncovered="6800"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["overlap"]),("held",400))
        r=changed(s,1,lambda d:d[1].update(x0="50",x1="90"))["scopes"][0]
        self.assertEqual((r["result"]["iw"],r["result"]["overlap"],r["result"]["union"]),(0,0,3200))
        r=changed(s,1,lambda d:d[1].update(x0="20",y0="30",x1="30",y1="40"))["scopes"][0]
        self.assertEqual((r["result"]["overlap"],r["result"]["union"]),(100,1600))
        for mutation in [lambda d:d[1].update(rect="A"),lambda d:d[1].update(x1="101"),lambda d:d[1].update(y1="40"),lambda d:d[1].update(x0="-1"),lambda d:d[1].update(unit="cm"),lambda d:d[1].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_anchor(self):
        s="label-two-anchor-translation-consistency-audit"
        r=changed(s,0,lambda d:d[0].update(tolerance="0",claimed_within="no"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["within"]),("held",False))
        r=changed(s,1,lambda d:d[1].update(observed_x="75",observed_y="47"))["scopes"][0]
        self.assertEqual((r["result"]["dx_b"],r["result"]["dy_b"],r["result"]["max"]),(-5,-3,10))
        r=changed(s,1,lambda d:d[1].update(observed_x="85",observed_y="53"))["scopes"][0]
        self.assertEqual((r["result"]["max"],r["result"]["within"]),(0,True))
        for mutation in [lambda d:d[1].update(anchor="A"),lambda d:d[1].update(source_x="10",source_y="10"),lambda d:d[1].update(observed_x="15",observed_y="13"),lambda d:d[1].update(observed_y="101"),lambda d:d[1].update(source_x=""),lambda d:d[1].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_turn(self):
        s="label-clockwise-quarter-turn-rectangle-coordinate-audit"
        r=changed(s,1,lambda d:d[1].update(x="60"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["x"]),("held",45))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:(d[0].update(y="65"),d[1].update(x="0")))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(rect="A"),lambda d:d[1].update(role="SOURCE"),lambda d:d[0].update(width="91"),lambda d:d[0].update(y="-1"),lambda d:d[1].update(height="0"),lambda d:d[1].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(convention="CCW"))["scopes"][0]["result"])
    def test_inventory(self):
        for s in SPECS:
            for mutation in [lambda d:d[0].update(admin=""),lambda d:d[0].update(complete="no"),lambda d:d[0].update(expected="0")]:
                self.assertEqual(changed(s,0,mutation)["scopes"][0]["status"],"held")
            r=changed(s,1,lambda d:d[0].update(scope=""))
            self.assertFalse(r["summary"]["all_aligned"])
            self.assertTrue(any(x["scope"]=="" and x["status"]=="held" for x in r["scopes"]))
            self.assertEqual(changed(s,1,lambda d:d.append({k:"" for k in d[0]})),json.loads((ROOT/"samples"/(s+".expected.json")).read_text()))
if __name__=="__main__":unittest.main()
