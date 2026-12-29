"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'academic-drop-normalized-score-exclusion-audit': ('academic_drop_normalized_score_exclusion_audit', ['academic-drop-normalized-score-exclusion-audit.authorities.csv', 'academic-drop-normalized-score-exclusion-audit.records.csv']), 'academic-remaining-point-target-feasibility': ('academic_remaining_point_target_feasibility', ['academic-remaining-point-target-feasibility.authorities.csv', 'academic-remaining-point-target-feasibility.records.csv']), 'academic-attempt-selection-cap-reconcile': ('academic_attempt_selection_cap_reconcile', ['academic-attempt-selection-cap-reconcile.authorities.csv', 'academic-attempt-selection-cap-reconcile.records.csv']), 'academic-status-conditioned-point-population': ('academic_status_conditioned_point_population', ['academic-status-conditioned-point-population.authorities.csv', 'academic-status-conditioned-point-population.records.csv']), 'academic-explicit-late-step-deduction-reconcile': ('academic_explicit_late_step_deduction_reconcile', ['academic-explicit-late-step-deduction-reconcile.authorities.csv', 'academic-explicit-late-step-deduction-reconcile.records.csv']), 'academic-repeat-credit-quality-point-reconcile': ('academic_repeat_credit_quality_point_reconcile', ['academic-repeat-credit-quality-point-reconcile.authorities.csv', 'academic-repeat-credit-quality-point-reconcile.records.csv'])}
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
    def test_drop(self):
        s="academic-drop-normalized-score-exclusion-audit"
        r=changed(s,0,lambda d:d[0].update(recorded_drop="A"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["dropped"]),("held","B"))
        r=changed(s,1,lambda d:d[1].update(protected="yes"))["scopes"][0]
        self.assertEqual(r["result"]["dropped"],"A")
        r=changed(s,1,lambda d:d[1].update(earned="60"))["scopes"][0]
        self.assertEqual(r["result"]["dropped"],"B")
        for mutation in [lambda d:d[1].update(priority="2"),lambda d:d[1].update(max_points="0"),lambda d:d[1].update(earned="101"),lambda d:d[1].update(admin=""),lambda d:d.append(dict(d[1])),lambda d:d[1].update(version="v2"),lambda d:d[1].update(observed_at="2027-01-01T13:00:00+00:00")]:
            r=changed(s,1,mutation)["scopes"][0]
            self.assertEqual((r["status"],r["known_expected"],r["result"]),("held",2,None))
    def test_target(self):
        s="academic-remaining-point-target-feasibility"
        r=changed(s,1,lambda d:d[0].update(target_bps="7750"))["scopes"][0]["result"]
        self.assertEqual((r["minimum_required"],r["outcome"]),(20,"feasible"))
        r=changed(s,1,lambda d:d[0].update(target_bps="7300",remaining_max="0"))["scopes"][0]["result"]
        self.assertEqual((r["minimum_required"],r["outcome"],r["no_remaining"]),(0,"already_safe",True))
        r=changed(s,1,lambda d:d[0].update(target_bps="7301",remaining_max="0"))["scopes"][0]["result"]
        self.assertEqual((r["minimum_required"],r["outcome"]),(1,"impossible"))
        for mutation in [lambda d:d[0].update(earned_so_far=""),lambda d:d[0].update(earned_so_far="101"),lambda d:d[0].update(remaining_max="-1"),lambda d:d[0].update(target_bps="10001"),lambda d:d[0].update(earned_so_far="0",possible_so_far="0",remaining_max="0")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_attempt(self):
        s="academic-attempt-selection-cap-reconcile"
        r=changed(s,0,lambda d:d[0].update(rule="LATEST_GRADED"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["selected"],r["result"]["capped_bps"]),("held","B",7000))
        r=changed(s,0,lambda d:d[0].update(reported_attempt="B"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["capped_bps"]),("held",7500))
        r=changed(s,1,lambda d:d[1].update(earned="8"))["scopes"][0]
        self.assertEqual(r["result"]["selected"],"B")
        r=changed(s,0,lambda d:d[0].update(cap_bps="0",reported_cap_bps="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["capped_bps"]),("aligned",0))
        for mutation in [lambda d:d[2].update(earned="0"),lambda d:d[1].update(sequence="1"),lambda d:d[1].update(state="UNKNOWN"),lambda d:d[0].update(max_points="0")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_status(self):
        s="academic-status-conditioned-point-population"
        r=changed(s,1,lambda d:d[1].update(state="EXCUSED",earned=""))["scopes"][0]["result"]
        self.assertEqual((r["current"]["denominator"],r["min_final"]["denominator"]),(10,20))
        r=changed(s,1,lambda d:d[1].update(state="GRADED"))["scopes"][0]["result"]
        self.assertEqual((r["current"]["denominator"],r["current"]["numerator"]),(20,8))
        r=changed(s,1,lambda d:[x.update(state="EXCUSED",earned="") for x in d])["scopes"][0]["result"]
        self.assertIsNone(r["current"]["floor_bps"]);self.assertIsNone(r["max_final"]["floor_bps"])
        for mutation in [lambda d:d[1].update(earned=""),lambda d:d[1].update(earned="1"),lambda d:d[2].update(earned="0"),lambda d:d[3].update(state="UNKNOWN"),lambda d:d[3].update(evidence="receipt-A")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_late(self):
        s="academic-explicit-late-step-deduction-reconcile"
        r=changed(s,1,lambda d:d[0].update(submitted="20",reported_adjusted="8"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["steps"]),("aligned",0))
        r=changed(s,1,lambda d:d[0].update(original="3",reported_adjusted="3"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["adjusted"],r["result"]["actual_deduction"]),("aligned",3,0))
        r=changed(s,1,lambda d:d[0].update(submitted="81",reported_adjusted="5"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["steps"],r["result"]["adjusted"]),("aligned",2,5))
        self.assertEqual(changed(s,1,lambda d:d[0].update(reported_adjusted="8"))["scopes"][0]["status"],"held")
        for mutation in [lambda d:d[0].update(step="0"),lambda d:d[0].update(floor_points="11"),lambda d:d[0].update(policy_receipt="")]:
            self.assertIsNone(changed(s,0,mutation)["scopes"][0]["result"])
    def test_repeat(self):
        s="academic-repeat-credit-quality-point-reconcile"
        r=changed(s,1,lambda d:d[1].update(earned_credit="no"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["verified_earned"],r["result"]["quality_denominator"]),("aligned",3,6))
        r=changed(s,1,lambda d:d[1].update(include_quality="no",quality_per_credit="",earned_credit="no"))["scopes"][0]
        self.assertEqual((r["result"]["quality_denominator"],r["result"]["attempted_credits"]),(3,6))
        r=changed(s,1,lambda d:d[0].update(quality_per_credit="0"))["scopes"][0]
        self.assertEqual((r["result"]["quality_numerator"],r["result"]["quality_denominator"]),(12,6))
        for mutation in [lambda d:d[1].update(state="WITHDRAWN"),lambda d:d[1].update(course="C1"),lambda d:d[1].update(quality_per_credit=""),lambda d:d[1].update(decision_receipt="decision-A"),lambda d:d[1].update(credits="101")]:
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
