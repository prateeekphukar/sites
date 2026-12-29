"""Actual CLI subprocess tests with fabricated metadata; no external actions."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'freelance-session-boundary-pause-net-split': ('freelance_session_boundary_pause_net_split', ['freelance-session-boundary-pause-net-split.sessions.csv', 'freelance-session-boundary-pause-net-split.pauses.csv', 'freelance-session-boundary-pause-net-split.reported.csv']), 'freelance-overlap-exclusive-minute-allocation': ('freelance_overlap_exclusive_minute_allocation', ['freelance-overlap-exclusive-minute-allocation.windows.csv', 'freelance-overlap-exclusive-minute-allocation.sessions.csv']), 'freelance-rounding-level-minute-comparison': ('freelance_rounding_level_minute_comparison', ['freelance-rounding-level-minute-comparison.groups.csv', 'freelance-rounding-level-minute-comparison.durations.csv', 'freelance-rounding-level-minute-comparison.reported.csv']), 'freelance-rate-version-window-minute-split': ('freelance_rate_version_window_minute_split', ['freelance-rate-version-window-minute-split.sessions.csv', 'freelance-rate-version-window-minute-split.windows.csv', 'freelance-rate-version-window-minute-split.breakdown.csv', 'freelance-rate-version-window-minute-split.totals.csv']), 'freelance-retainer-carry-cohort-expiry-cap': ('freelance_retainer_carry_cohort_expiry_cap', ['freelance-retainer-carry-cohort-expiry-cap.periods.csv', 'freelance-retainer-carry-cohort-expiry-cap.cohorts.csv', 'freelance-retainer-carry-cohort-expiry-cap.usage.csv']), 'freelance-time-export-revision-delta-reconcile': ('freelance_time_export_revision_delta_reconcile', ['freelance-time-export-revision-delta-reconcile.records.csv', 'freelance-time-export-revision-delta-reconcile.segments.csv', 'freelance-time-export-revision-delta-reconcile.adjustments.csv'])}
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
    def test_boundary(self):
        slug="freelance-session-boundary-pause-net-split"
        v=changed(slug,2,lambda d:d[1].update(reported_before="10",reported_after="20"));self.assertEqual(v["sessions"][1]["status"],"aligned");self.assertEqual(v["sessions"][1]["net_total"],30)
        v=changed(slug,1,lambda d:d[2].update(start_min="1440"));self.assertEqual(v["sessions"][1]["pause_union_before"],20);self.assertEqual(v["sessions"][1]["pause_union_after"],10)
        for fn in [lambda d:d[0].update(start_min="1409"),lambda d:d[0].update(end_min="1430"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(start_min="NaN")]:
            v=changed(slug,1,fn);self.assertIsNone(v["sessions"][0]["net_total"])
        v=changed(slug,0,lambda d:d[2].update(no_pauses_affirmed="no"));self.assertIsNone(v["sessions"][2]["net_total"])
        v=changed(slug,0,lambda d:d[0].update(boundary_min="1410"));self.assertIsNone(v["sessions"][0]["net_total"])
        v=changed(slug,0,lambda d:d[0].update(session_admin=""));self.assertEqual(v["sessions"][0]["declared_pause_count"],1);self.assertIsNone(v["sessions"][0]["net_total"])
    def test_overlap(self):
        slug="freelance-overlap-exclusive-minute-allocation"
        v=changed(slug,1,lambda d:d[1].update(start_min="60"));self.assertEqual(v["windows"][0]["contested_minutes"],0);self.assertEqual(v["windows"][0]["unique_union_minutes"],90)
        v=changed(slug,1,lambda d:d[1].update(start_min="10",end_min="20"));self.assertEqual(v["windows"][0]["contested_minutes"],10);self.assertEqual(v["windows"][0]["unique_union_minutes"],60)
        for fn in [lambda d:d[0].update(end_min="91"),lambda d:d[0].update(end_min="0"),lambda d:d.append(d[0].copy()),lambda d:d[1].update(project="PROJ1"),lambda d:d[0].update(revision="v9")]:
            v=changed(slug,1,fn);self.assertIsNone(v["windows"][0]["unique_union_minutes"])
        v=changed(slug,0,lambda d:d[0].update(complete_pair="no"));self.assertIsNone(v["windows"][0]["contested_minutes"])
    def test_rounding(self):
        slug="freelance-rounding-level-minute-comparison"
        v=changed(slug,2,lambda d:d[1].update(rule="pooled"));self.assertEqual(v["groups"][2]["status"],"aligned")
        v=changed(slug,2,lambda d:d[0].update(rule="per_session"));self.assertEqual(v["groups"][0]["status"],"hold_rounding_rule_mismatch")
        for fn in [lambda d:d[0].update(duration_minutes=""),lambda d:d[0].update(duration_minutes="1.5"),lambda d:d[0].update(duration_minutes="-1"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,1,fn);self.assertIsNone(v["groups"][0]["exact_minutes"])
        v=changed(slug,0,lambda d:d[0].update(increment_minutes="0"));self.assertIsNone(v["groups"][0]["pooled_ceiling"])
        v=changed(slug,1,lambda d:d[0].update(duration_minutes="0"));self.assertEqual(v["groups"][0]["per_session_ceiling"],15);self.assertEqual(v["groups"][0]["pooled_ceiling"],15)
    def test_rate_windows(self):
        slug="freelance-rate-version-window-minute-split"
        v=changed(slug,1,lambda d:d[1].update(start_min="20",end_min="50"));self.assertEqual(v["sessions"][0]["gap_minutes"],10);self.assertEqual(v["sessions"][0]["overlap_minutes"],10);self.assertIsNone(v["sessions"][0]["total_points"])
        v=changed(slug,1,lambda d:d[1].update(start_min="40"));self.assertEqual(v["sessions"][0]["gap_minutes"],10);self.assertIsNone(v["sessions"][0]["total_points"])
        v=changed(slug,1,lambda d:d[0].update(points_per_minute="0"));self.assertEqual(v["sessions"][0]["total_points"],90);self.assertEqual(v["sessions"][0]["status"],"hold_report_mismatch")
        for fn in [lambda d:d[0].update(points_per_minute=""),lambda d:d.append(d[0].copy()),lambda d:d[1].update(rate_version="RATE1"),lambda d:d[1].update(revision="v9")]:
            v=changed(slug,1,fn);self.assertIsNone(v["sessions"][0]["total_points"])
        v=changed(slug,2,lambda d:d[0].update(recorded_minutes="29"));self.assertEqual(v["sessions"][0]["status"],"hold_report_mismatch")
        v=changed(slug,3,lambda d:d[0].update(recorded_total="180"));self.assertEqual(v["sessions"][0]["status"],"hold_report_mismatch")
    def test_retainer(self):
        slug="freelance-retainer-carry-cohort-expiry-cap"
        v=changed(slug,1,lambda d:d[0].update(expiry_day="101"));self.assertEqual(v["periods"][0]["remaining"],30);self.assertEqual(v["periods"][0]["cap_excluded"],20)
        def reverse(d):d[2]["priority"]="2";d[3]["priority"]="1"
        v=changed(slug,1,reverse);self.assertEqual(v["periods"][1]["cohorts"][0]["cohort"],"CO2");self.assertEqual(v["periods"][1]["cohorts"][0]["carry_accepted"],40);self.assertEqual(v["periods"][1]["cohorts"][1]["carry_accepted"],20)
        for fn in [lambda d:d[0].update(remainder_minutes=""),lambda d:d[1].update(priority="1"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(expiry_day="3651")]:
            v=changed(slug,1,fn);self.assertIsNone(v["periods"][0]["remaining"])
        v=changed(slug,0,lambda d:d[0].update(carry_cap="0"));self.assertEqual(v["periods"][0]["overage"],30);self.assertEqual(v["periods"][0]["carry_used"],0)
        v=changed(slug,0,lambda d:d[0].update(consumption_rule="fresh_before_carry"));self.assertIsNone(v["periods"][0]["remaining"])
        v=changed(slug,0,lambda d:d[2].update(no_cohorts_affirmed="no"));self.assertIsNone(v["periods"][2]["overage"])
    def test_delta(self):
        slug="freelance-time-export-revision-delta-reconcile"
        v=changed(slug,2,lambda d:d[0].update(adjustment_minutes="-5"));self.assertEqual(v["records"][0]["status"],"aligned");self.assertEqual(v["records"][0]["replacement_minutes"],55)
        for fn in [lambda d:d[0].update(minutes=""),lambda d:d[0].update(revision="old1"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(minutes="-1")]:
            v=changed(slug,1,fn);self.assertIsNone(v["records"][0]["replacement_minutes"])
        v=changed(slug,0,lambda d:d[1].update(void_evidence=""));self.assertIsNone(v["records"][1]["delta_minutes"])
        v=changed(slug,0,lambda d:d[0].update(current_revision="old1"));self.assertIsNone(v["records"][0]["delta_minutes"])
        v=changed(slug,2,lambda d:d[0].update(old_revision="old9"));self.assertEqual(v["records"][0]["delta_minutes"],-5);self.assertEqual(v["records"][0]["status"],"hold_invalid")
        v=changed(slug,2,lambda d:d[2].update(adjustment_minutes=""));self.assertEqual(v["records"][2]["delta_minutes"],0);self.assertEqual(v["records"][2]["status"],"hold_invalid")
if __name__=="__main__":unittest.main()
