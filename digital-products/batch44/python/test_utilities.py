"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'salon-three-phase-staff-vs-station-occupancy-audit': ('salon_three_phase_staff_vs_station_occupancy_audit', ['salon-three-phase-staff-vs-station-occupancy-audit.authorities.csv', 'salon-three-phase-staff-vs-station-occupancy-audit.records.csv']), 'salon-two-resource-grid-slot-intersection-audit': ('salon_two_resource_grid_slot_intersection_audit', ['salon-two-resource-grid-slot-intersection-audit.authorities.csv', 'salon-two-resource-grid-slot-intersection-audit.records.csv']), 'salon-three-request-distinct-station-matching-audit': ('salon_three_request_distinct_station_matching_audit', ['salon-three-request-distinct-station-matching-audit.authorities.csv', 'salon-three-request-distinct-station-matching-audit.records.csv']), 'salon-three-service-precedence-parallel-span-audit': ('salon_three_service_precedence_parallel_span_audit', ['salon-three-service-precedence-parallel-span-audit.authorities.csv', 'salon-three-service-precedence-parallel-span-audit.records.csv']), 'salon-duration-snapshot-override-precedence-audit': ('salon_duration_snapshot_override_precedence_audit', ['salon-duration-snapshot-override-precedence-audit.authorities.csv', 'salon-duration-snapshot-override-precedence-audit.records.csv']), 'salon-three-addon-included-minute-closure-audit': ('salon_three_addon_included_minute_closure_audit', ['salon-three-addon-included-minute-closure-audit.authorities.csv', 'salon-three-addon-included-minute-closure-audit.records.csv'])}
ADVERSARIAL=[('salon-three-phase-staff-vs-station-occupancy-audit', 1, 'salon-three-phase-staff-vs-station-occupancy-audit.records.adversarial.csv', 'salon-three-phase-staff-vs-station-occupancy-audit.adversarial.expected.json'), ('salon-two-resource-grid-slot-intersection-audit', 0, 'salon-two-resource-grid-slot-intersection-audit.authorities.adversarial.csv', 'salon-two-resource-grid-slot-intersection-audit.adversarial.expected.json'), ('salon-three-request-distinct-station-matching-audit', 0, 'salon-three-request-distinct-station-matching-audit.authorities.adversarial.csv', 'salon-three-request-distinct-station-matching-audit.adversarial.expected.json'), ('salon-three-service-precedence-parallel-span-audit', 0, 'salon-three-service-precedence-parallel-span-audit.authorities.adversarial.csv', 'salon-three-service-precedence-parallel-span-audit.adversarial.expected.json'), ('salon-duration-snapshot-override-precedence-audit', 0, 'salon-duration-snapshot-override-precedence-audit.authorities.adversarial.csv', 'salon-duration-snapshot-override-precedence-audit.adversarial.expected.json'), ('salon-three-addon-included-minute-closure-audit', 1, 'salon-three-addon-included-minute-closure-audit.records.adversarial.csv', 'salon-three-addon-included-minute-closure-audit.adversarial.expected.json')]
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
    def test_occupancy(self):
        s="salon-three-phase-staff-vs-station-occupancy-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_staff="60"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["staff"]),("held",30))
        r=changed(s,1,lambda d:d[1].update(minutes="0"))["scopes"][0]
        self.assertEqual((r["result"]["gap_start"],r["result"]["gap_end"],r["result"]["station"],r["result"]["staff"]),(25,25,30,30))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(minutes="-1"),lambda d:d[1].update(release_receipt=""),lambda d:d[1].update(release_receipt="receipt-R1"),lambda d:d[1].update(staff_state="OCCUPIED"),lambda d:d[1].update(phase="A"),lambda d:d[0].update(release_receipt="unexpected")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_grid(self):
        s="salon-two-resource-grid-slot-intersection-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_count="4"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["count"]),("held",3))
        r=changed(s,0,lambda d:d[0].update(duration="70",claimed_count="0",claimed_first="NULL",claimed_last="NULL"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["first"]),("aligned",None))
        r=changed(s,0,lambda d:d[0].update(duration="60",claimed_count="1",claimed_last="30"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(grid_step="0"),lambda d:d[0].update(duration="0"),lambda d:d[0].update(claimed_first=""),lambda d:d[0].update(origin="-1")]:
            self.assertIsNone(changed(s,0,mutation)["scopes"][0]["result"])
        for mutation in [lambda d:d[1].update(resource="S"),lambda d:d[1].update(end="24"),lambda d:d[1].update(role="STAFF")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_matching(self):
        s="salon-three-request-distinct-station-matching-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_a="Y",claimed_b="Z",claimed_c="X"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,0,lambda d:d[0].update(claimed_a="Y",claimed_b="X",claimed_c="Z"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["claim_eligible"]),("held",False))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(allow_x="2"),lambda d:d[1].update(allow_x=""),lambda d:d[1].update(request="A"),lambda d:d[1].update(position="1"),lambda d:d[1].update(request="X")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(claimed_b="X"))["scopes"][0]["result"])
    def test_span(self):
        s="salon-three-service-precedence-parallel-span-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_b_start="29"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["b_start"]),("held",30))
        r=changed(s,1,lambda d:d[2].update(duration="60"))["scopes"][0]
        self.assertEqual((r["result"]["elapsed"],r["result"]["sum"],r["result"]["overlap"]),(60,115,55))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[2].update(resource="R"),lambda d:d[2].update(duration="0"),lambda d:d[2].update(duration=""),lambda d:d[2].update(role="B"),lambda d:d[2].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_override(self):
        s="salon-duration-snapshot-override-precedence-audit"
        r=changed(s,1,lambda d:d[2].update(state="PRESENT",duration="50"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["effective"],r["result"]["source"],r["result"]["historic"],r["result"]["delta"]),("held",50,"APPOINTMENT",45,5))
        r=changed(s,1,lambda d:d[1].update(state="NONE",duration="NONE"))["scopes"][0]
        self.assertEqual((r["result"]["effective"],r["result"]["source"]),(45,"DEFAULT"))
        r=changed(s,0,lambda d:d[0].update(claimed_historic="60"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["historic"]),("held",45))
        for mutation in [lambda d:d[2].update(duration=""),lambda d:d[2].update(state="NONE",duration="50"),lambda d:d[2].update(state="PRESENT",duration="NONE"),lambda d:d[2].update(data_revision="R1"),lambda d:d[3].update(state="NONE",duration="NONE"),lambda d:d[1].update(role="DEFAULT")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_addons(self):
        s="salon-three-addon-included-minute-closure-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_added="20",claimed_total="60"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["added"]),("held",10))
        r=changed(s,1,lambda d:d[2].update(eligibility="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[1].update(included="1",claimed_extra="0"))["scopes"][0]
        self.assertEqual((r["result"]["total"],r["result"]["included"]),(40,3))
        for mutation in [lambda d:d[1].update(eligibility="0"),lambda d:d[1].update(included="2"),lambda d:d[1].update(addon="A"),lambda d:d[1].update(qty=""),lambda d:d[1].update(unit_minutes="-1"),lambda d:d[1].update(evidence="receipt-R1")]:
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
