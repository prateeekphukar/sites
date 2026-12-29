"""Actual stand-alone CLI subprocess regression cases; no real data."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'event-seating-pair-constraint-audit': ('event_seating_pair_constraint_audit', ['event-seating-pair-constraint-audit.seating.csv', 'event-seating-pair-constraint-audit.constraints.csv']), 'event-confirmed-meal-count-reconcile': ('event_confirmed_meal_count_reconcile', ['event-confirmed-meal-count-reconcile.guests.csv', 'event-confirmed-meal-count-reconcile.tally.csv']), 'peer-review-pair-allocation-coverage': ('peer_review_pair_allocation_coverage', ['peer-review-pair-allocation-coverage.roster.csv', 'peer-review-pair-allocation-coverage.pairs.csv']), 'peer-review-assignment-submission-reconcile': ('peer_review_assignment_submission_reconcile', ['peer-review-assignment-submission-reconcile.required.csv', 'peer-review-assignment-submission-reconcile.receipts.csv']), 'software-named-seat-entitlement-audit': ('software_named_seat_entitlement_audit', ['software-named-seat-entitlement-audit.plans.csv', 'software-named-seat-entitlement-audit.seats.csv']), 'software-seat-release-evidence-reconcile': ('software_seat_release_evidence_reconcile', ['software-seat-release-evidence-reconcile.required.csv', 'software-seat-release-evidence-reconcile.observations.csv'])}
def invoke(slug,paths=None,cutoff=NOW):
    stem,files=SPECS[slug]
    return subprocess.run([sys.executable,str(ROOT/(stem+".py")),*map(str,paths or [ROOT/"samples"/f for f in files]),"--as-of",cutoff],capture_output=True,text=True)
def changed(slug,index,fn):
    _,files=SPECS[slug]
    with tempfile.TemporaryDirectory() as td:
        paths=[ROOT/"samples"/f for f in files]
        src=paths[index]
        with src.open(newline="") as f:
            reader=csv.DictReader(f);headers=reader.fieldnames;data=list(reader)
        fn(data)
        dest=Path(td)/src.name
        with dest.open("w",newline="") as f:
            w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(data)
        paths[index]=dest
        r=invoke(slug,paths)
        assert r.returncode==0,r.stderr
        return json.loads(r.stdout)
class TestUtilities(unittest.TestCase):
    def test_all_exact_cli(self):
        for slug in SPECS:
            with self.subTest(slug=slug):
                r=invoke(slug)
                self.assertEqual(r.returncode,0,r.stderr)
                self.assertEqual(json.loads(r.stdout),json.loads((ROOT/"samples"/(slug+".expected.json")).read_text()))
    def test_cutoff_and_schema(self):
        for slug in SPECS:
            with self.subTest(slug=slug):
                self.assertEqual(invoke(slug,cutoff="2027-01-01T12:00:00").returncode,2)
                with tempfile.TemporaryDirectory() as td:
                    bad=Path(td)/"bad.csv";bad.write_text("wrong,wrong\n1,2\n")
                    paths=[ROOT/"samples"/f for f in SPECS[slug][1]];paths[0]=bad
                    self.assertEqual(invoke(slug,paths).returncode,2)
    def test_seating(self):
        slug="event-seating-pair-constraint-audit"
        for fn in [lambda d:d[0].update(constraint_id=""),lambda d:d.append({**d[0],"guest_a":"B","guest_b":"A","relation":"apart","constraint_id":"R9","evidence":"r9"}),lambda d:d[0].update(revision="v9")]:
            v=changed(slug,1,fn);self.assertNotEqual(v["pairs"][0]["status"],"satisfied")
        v=changed(slug,0,lambda d:d[0].update(attending="no",table="",seat_id=""));self.assertEqual(v["pairs"][0]["status"],"hold_unknown_assignment");self.assertEqual(v["held_seating"],[])
        v=changed(slug,0,lambda d:d[0].update(assignment_id=""));self.assertEqual(v["pairs"][0]["status"],"hold_unknown_assignment")
    def test_meals(self):
        slug="event-confirmed-meal-count-reconcile"
        v=changed(slug,0,lambda d:d[3].update(confirmation_id="C4"));self.assertEqual([x["difference"] for x in v["meal_counts"]],[1,-1,0])
        v=changed(slug,0,lambda d:d[3].update(confirmation_id="C4",meal_code="pending"));self.assertIsNone(v["meal_counts"][0]["difference"])
        v=changed(slug,1,lambda d:d[0].update(tally_id=""));self.assertEqual(len(v["meal_counts"]),3);self.assertEqual(v["meal_counts"][0]["status"],"hold_invalid")
        v=changed(slug,0,lambda d:d[3].update(confirmation_id="C4",meal_code="none"));self.assertEqual([x["difference"] for x in v["meal_counts"]],[0,-1,0])
    def test_allocation(self):
        slug="peer-review-pair-allocation-coverage"
        v=changed(slug,0,lambda d:d[0].update(roster_id=""));self.assertEqual(v["required_in"],3);self.assertEqual(v["covered_in"],0)
        v=changed(slug,1,lambda d:d.append(d[0].copy()));self.assertEqual(v["covered_in"],1)
        v=changed(slug,0,lambda d:[x.update(required_in="0",required_out="0") for x in d]);self.assertIsNone(v["coverage_in"]);self.assertFalse(v["all_aligned"])
    def test_receipt(self):
        slug="peer-review-assignment-submission-reconcile"
        for fn in [lambda d:d[0].update(draft_revision="v9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(received_at="2027-01-01T12:00:01+00:00")]:
            v=changed(slug,1,fn);self.assertEqual(v["on_time"],0);self.assertEqual(v["required"],3)
    def test_entitlement(self):
        slug="software-named-seat-entitlement-audit"
        v=changed(slug,1,lambda d:d[1].update(state="active",user="U1"));self.assertEqual(v["plans"][0]["known_active"],0);self.assertIsNone(v["plans"][0]["active_minus_allowance"])
        v=changed(slug,0,lambda d:d[1].update(allowance=""));self.assertEqual(v["plans"][1]["status"],"hold_plan")
        v=changed(slug,1,lambda d:d[1].update(state="inactive"));self.assertEqual(v["plans"][0]["active_minus_allowance"],-1)
    def test_release(self):
        slug="software-seat-release-evidence-reconcile"
        for fn in [lambda d:d[0].update(user="U99"),lambda d:d[0].update(observed_at="2027-01-01T09:59:59+00:00"),lambda d:d.append(d[0].copy())]:
            v=changed(slug,1,fn);self.assertEqual(v["recorded_deassigned"],0);self.assertEqual(v["required"],4)
        v=changed(slug,0,lambda d:d[0].update(requirement_id=""));self.assertEqual(v["required"],4);self.assertEqual(v["recorded_deassigned"],0)
    def test_empty_and_unknown_keys(self):
        slug="software-seat-release-evidence-reconcile"
        v=changed(slug,0,lambda d:d.append({k:"" for k in d[0]}));self.assertEqual(v["required"],4)
        v=changed(slug,0,lambda d:d[0].update(seat=""));self.assertEqual(v["required"],3);self.assertIsNone(v["coverage"])
if __name__=="__main__":unittest.main()
