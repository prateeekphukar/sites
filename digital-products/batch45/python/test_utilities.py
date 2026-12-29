"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'timecode-2997-drop-label-index-audit': ('timecode_2997_drop_label_index_audit', ['timecode-2997-drop-label-index-audit.authorities.csv', 'timecode-2997-drop-label-index-audit.records.csv']), 'timecode-24h-single-rollover-duration-audit': ('timecode_24h_single_rollover_duration_audit', ['timecode-24h-single-rollover-duration-audit.authorities.csv', 'timecode-24h-single-rollover-duration-audit.records.csv']), 'timecode-three-segment-rational-rounding-drift-audit': ('timecode_three_segment_rational_rounding_drift_audit', ['timecode-three-segment-rational-rounding-drift-audit.authorities.csv', 'timecode-three-segment-rational-rounding-drift-audit.records.csv']), 'timecode-preserve-count-vs-duration-ratio-audit': ('timecode_preserve_count_vs_duration_ratio_audit', ['timecode-preserve-count-vs-duration-ratio-audit.authorities.csv', 'timecode-preserve-count-vs-duration-ratio-audit.records.csv']), 'timecode-ndf-nominal-clock-drift-audit': ('timecode_ndf_nominal_clock_drift_audit', ['timecode-ndf-nominal-clock-drift-audit.authorities.csv', 'timecode-ndf-nominal-clock-drift-audit.records.csv']), 'timecode-frame-to-sample-boundary-rational-audit': ('timecode_frame_to_sample_boundary_rational_audit', ['timecode-frame-to-sample-boundary-rational-audit.authorities.csv', 'timecode-frame-to-sample-boundary-rational-audit.records.csv'])}
ADVERSARIAL=[('timecode-2997-drop-label-index-audit', 1, 'timecode-2997-drop-label-index-audit.records.adversarial.csv', 'timecode-2997-drop-label-index-audit.adversarial.expected.json'), ('timecode-24h-single-rollover-duration-audit', 0, 'timecode-24h-single-rollover-duration-audit.authorities.adversarial.csv', 'timecode-24h-single-rollover-duration-audit.adversarial.expected.json'), ('timecode-three-segment-rational-rounding-drift-audit', 0, 'timecode-three-segment-rational-rounding-drift-audit.authorities.adversarial.csv', 'timecode-three-segment-rational-rounding-drift-audit.adversarial.expected.json'), ('timecode-preserve-count-vs-duration-ratio-audit', 1, 'timecode-preserve-count-vs-duration-ratio-audit.records.adversarial.csv', 'timecode-preserve-count-vs-duration-ratio-audit.adversarial.expected.json'), ('timecode-ndf-nominal-clock-drift-audit', 0, 'timecode-ndf-nominal-clock-drift-audit.authorities.adversarial.csv', 'timecode-ndf-nominal-clock-drift-audit.adversarial.expected.json'), ('timecode-frame-to-sample-boundary-rational-audit', 0, 'timecode-frame-to-sample-boundary-rational-audit.authorities.adversarial.csv', 'timecode-frame-to-sample-boundary-rational-audit.adversarial.expected.json')]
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
    def test_adversarial_fixtures(self):
        for s,index,name,exp in ADVERSARIAL:
            paths=[ROOT/"samples"/f for f in SPECS[s][1]]
            paths[index]=ROOT/"samples"/name
            r=invoke(s,paths);self.assertEqual(r.returncode,0,r.stderr)
            self.assertEqual(json.loads(r.stdout),json.loads((ROOT/"samples"/exp).read_text()))
    def test_df(self):
        s="timecode-2997-drop-label-index-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_index="18000"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["index"]),("held",17982))
        r=changed(s,1,lambda d:d[0].update(minutes="1",frame="2"))["scopes"][0]
        self.assertEqual((r["result"]["index"],r["result"]["skipped"]),(1800,2))
        r=changed(s,1,lambda d:d[0].update(hours="0",minutes="0",seconds="0",frame="0"))["scopes"][0]
        self.assertEqual(r["result"]["index"],0)
        for mutation in [lambda d:d[0].update(minutes="1",frame="0"),lambda d:d[0].update(hours="24"),lambda d:d[0].update(seconds="60"),lambda d:d[0].update(frame="30"),lambda d:d[0].update(frame="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(denominator="1000"))["scopes"][0]["result"])
    def test_rollover(self):
        s="timecode-24h-single-rollover-duration-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_exclusive="3"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["exclusive"]),("held",2))
        r=changed(s,1,lambda d:d[1].update(index="0"))["scopes"][0]
        self.assertEqual((r["result"]["exclusive"],r["result"]["inclusive"]),(1,2))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(index="2073600"),lambda d:d[1].update(role="START"),lambda d:d[1].update(index="2073599"),lambda d:d[1].update(index=""),lambda d:d[1].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(wrap="no"))["scopes"][0]["result"])
    def test_rounding(self):
        s="timecode-three-segment-rational-rounding-drift-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_aggregate="9"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["aggregate"]),("held",8))
        r=changed(s,1,lambda d:[x.update(frames="0",claimed_rounded="0") for x in d if x["role"]=="SEGMENT"])["scopes"][0]
        self.assertEqual((r["result"]["individual"],r["result"]["aggregate"],r["result"]["delta"]),(0,0,0))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(denominator="0"),lambda d:d[1].update(numerator="60001"),lambda d:d[2].update(position="2"),lambda d:d[2].update(frames="1000001"),lambda d:d[2].update(claimed_rounded=""),lambda d:d[2].update(evidence="receipt-SRC")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_preserve(self):
        s="timecode-preserve-count-vs-duration-ratio-audit"
        r=changed(s,1,lambda d:d[1].update(numerator="30"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["target_count"],r["result"]["delta"]),("held",30030,-201000))
        r=changed(s,1,lambda d:d[2].update(frames="0"))["scopes"][0]
        self.assertEqual((r["result"]["target_count"],r["result"]["source_ms"],r["result"]["delta"]),(0,0,0))
        r=changed(s,1,lambda d:d[1].update(numerator="24000",denominator="1001"))["scopes"][0]
        self.assertEqual((r["result"]["target_count"],r["result"]["delta"]),(24000,0))
        for mutation in [lambda d:d[1].update(role="SOURCE"),lambda d:d[1].update(frames="0"),lambda d:d[1].update(denominator="1002"),lambda d:d[2].update(frames=""),lambda d:d[2].update(evidence="receipt-SRC")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_ndf(self):
        s="timecode-ndf-nominal-clock-drift-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_delta="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["delta"]),("held",3600))
        r=changed(s,1,lambda d:d[1].update(frames="0"))["scopes"][0]
        self.assertEqual((r["result"]["nominal_ms"],r["result"]["actual_ms"],r["result"]["delta"]),(0,0,0))
        r=changed(s,1,lambda d:d[0].update(nominal="24",numerator="24000"))["scopes"][0]
        self.assertEqual((r["result"]["nominal_ms"],r["result"]["actual_ms"],r["result"]["delta"]),(4500000,4504500,4500))
        for mutation in [lambda d:d[0].update(nominal="25",numerator="25000"),lambda d:d[0].update(numerator="30",denominator="1"),lambda d:d[1].update(frames=""),lambda d:d[1].update(role="RATE"),lambda d:d[0].update(unit="record")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_sample(self):
        s="timecode-frame-to-sample-boundary-rational-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_nearest="4804"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["nearest"]),("held",4805))
        r=changed(s,1,lambda d:d[1].update(value="5"))["scopes"][0]
        self.assertEqual((r["result"]["floor"],r["result"]["remainder"],r["result"]["ceil"],r["result"]["nearest"]),(8008,0,8008,8008))
        r=changed(s,1,lambda d:d[1].update(value="0"))["scopes"][0]
        self.assertEqual((r["result"]["floor"],r["result"]["remainder"],r["result"]["ceil"]),(0,0,0))
        for mutation in [lambda d:d[2].update(value="0"),lambda d:d[2].update(value="96001"),lambda d:d[0].update(numerator="0"),lambda d:d[1].update(value=""),lambda d:d[1].update(role="SAMPLE_RATE"),lambda d:d[1].update(evidence="receipt-RATE")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_inventory(self):
        for s in SPECS:
            for mutation in [lambda d:d[0].update(admin=""),lambda d:d[0].update(complete="no"),lambda d:d[0].update(expected="0"),lambda d:d[0].update(evidence="*")]:
                self.assertEqual(changed(s,0,mutation)["scopes"][0]["status"],"held")
            r=changed(s,1,lambda d:d[0].update(scope=""))
            self.assertFalse(r["summary"]["all_aligned"])
            self.assertTrue(any(x["scope"]=="" and x["status"]=="held" for x in r["scopes"]))
            self.assertEqual(changed(s,1,lambda d:d.append({k:"" for k in d[0]})),json.loads((ROOT/"samples"/(s+".expected.json")).read_text()))
if __name__=="__main__":unittest.main()
