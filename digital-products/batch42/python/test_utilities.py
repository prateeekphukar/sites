"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'repair-accessory-custody-partition-audit': ('repair_accessory_custody_partition_audit', ['repair-accessory-custody-partition-audit.authorities.csv', 'repair-accessory-custody-partition-audit.records.csv']), 'repair-revised-estimate-line-decision-crosswalk': ('repair_revised_estimate_line_decision_crosswalk', ['repair-revised-estimate-line-decision-crosswalk.authorities.csv', 'repair-revised-estimate-line-decision-crosswalk.records.csv']), 'repair-two-receipt-hold-release-closure': ('repair_two_receipt_hold_release_closure', ['repair-two-receipt-hold-release-closure.authorities.csv', 'repair-two-receipt-hold-release-closure.records.csv']), 'repair-two-ticket-reservation-release-closure': ('repair_two_ticket_reservation_release_closure', ['repair-two-ticket-reservation-release-closure.authorities.csv', 'repair-two-ticket-reservation-release-closure.records.csv']), 'repair-replacement-serial-alias-lineage-audit': ('repair_replacement_serial_alias_lineage_audit', ['repair-replacement-serial-alias-lineage-audit.authorities.csv', 'repair-replacement-serial-alias-lineage-audit.records.csv']), 'repair-two-wait-reason-exclusive-clock-audit': ('repair_two_wait_reason_exclusive_clock_audit', ['repair-two-wait-reason-exclusive-clock-audit.authorities.csv', 'repair-two-wait-reason-exclusive-clock-audit.records.csv'])}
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
    def test_custody(self):
        s="repair-accessory-custody-partition-audit"
        r=changed(s,1,lambda d:(d[1].update(outstanding="1"),d[2].update(returned="3")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["total_excess"],r["result"]["total_unaccounted"]),("aligned",0,0))
        r=changed(s,1,lambda d:d[0].update(returned="3"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["total_excess"]),("held",2))
        r=changed(s,1,lambda d:d[0].update(intake="0",returned="0",retained="0",outstanding="0",retention_receipt=""))["scopes"][0]
        self.assertTrue(r["result"]["accessories"][0]["aligned"])
        for mutation in [lambda d:d[0].update(retention_receipt=""),lambda d:d[0].update(retention_receipt="receipt-R1"),lambda d:d[1].update(accessory="A"),lambda d:d[1].update(outstanding=""),lambda d:d[1].update(returned="-1"),lambda d:d[1].update(unit="g")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_crosswalk(self):
        s="repair-revised-estimate-line-decision-crosswalk"
        r=changed(s,1,lambda d:(d[4].update(fingerprint="fp2"),d[5].update(line="C",fingerprint="fp3")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["counts"]),("held",{"unchanged_prior_accepted":2,"nonaccepted":1}))
        r=changed(s,1,lambda d:(d[4].update(fingerprint="fp2"),d[5].update(line="C",fingerprint="fp3"),d[1].update(decision="ACCEPTED")))["scopes"][0]
        self.assertEqual((r["status"],all(not x["current_approval_inferred"] for x in r["result"]["lines"])),("aligned",True))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["result"]["counts"],{"changed_fingerprint":1,"unchanged_prior_accepted":1,"unmatched":1})
        for mutation in [lambda d:d[4].update(line="A"),lambda d:d[4].update(revision="old"),lambda d:d[4].update(fingerprint=""),lambda d:d[4].update(decision="ACCEPTED"),lambda d:d[0].update(decision=""),lambda d:d[0].update(line="A")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_receipts(self):
        s="repair-two-receipt-hold-release-closure"
        r=changed(s,1,lambda d:d[0].update(released="0"))["scopes"][0]
        self.assertEqual((r["result"]["outstanding"],r["result"]["held_remaining"],r["result"]["accepted_after_release"]),(4,4,8))
        r=changed(s,0,lambda d:d[0].update(order_qty="16"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["outstanding"]),("aligned",0))
        r=changed(s,1,lambda d:d[1].update(gross="0",accepted="0",held="0",rejected="0",released="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["outstanding"]),("aligned",10))
        for mutation in [lambda d:d[0].update(released="4"),lambda d:d[0].update(held="2"),lambda d:d[1].update(receipt="A"),lambda d:d[1].update(gross=""),lambda d:d[1].update(unit="g")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(order_qty="15"))["scopes"][0]["result"])
    def test_tickets(self):
        s="repair-two-ticket-reservation-release-closure"
        r=changed(s,1,lambda d:d[0].update(released="5"))["scopes"][0]
        self.assertEqual((r["result"]["onhand"],r["result"]["held"],r["result"]["unreserved"]),(15,4,11))
        r=changed(s,0,lambda d:d[0].update(opening="15"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["unreserved"]),("aligned",3))
        r=changed(s,1,lambda d:[x.update(issued="0",released="0") for x in d])["scopes"][0]
        self.assertEqual((r["result"]["onhand"],r["result"]["held"],r["result"]["unreserved"]),(20,15,5))
        for mutation in [lambda d:d[0].update(released="6"),lambda d:d[1].update(ticket="A"),lambda d:d[1].update(issued=""),lambda d:d[1].update(reserved="20"),lambda d:d[1].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(opening="14"))["scopes"][0]["result"])
    def test_lineage(self):
        s="repair-replacement-serial-alias-lineage-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_terminal="S2"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["terminal"]),("held","S3"))
        r=changed(s,0,lambda d:d[0].update(initial_alias="S3",terminal_alias="S1",claimed_terminal="S1"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["chain"]),("held",["S1","S2","S3"]))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(predecessor="S1"),lambda d:d[1].update(successor="S1"),lambda d:d[1].update(successor="X"),lambda d:d[1].update(sequence="1"),lambda d:d[1].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(terminal_alias="S2"))["scopes"][0]["result"])
    def test_clock(self):
        s="repair-two-wait-reason-exclusive-clock-audit"
        r=changed(s,1,lambda d:d[1].update(start="70"))["scopes"][0]
        self.assertEqual((r["result"]["both"],r["result"]["union"]),(0,90))
        r=changed(s,1,lambda d:d[1].update(start="50",end="50"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["parts_only"],r["result"]["neither"]),("aligned",0,60))
        r=changed(s,1,lambda d:d[1].update(start="10",end="70"))["scopes"][0]
        self.assertEqual((r["result"]["both"],r["result"]["approval_only"],r["result"]["parts_only"]),(60,0,0))
        for mutation in [lambda d:d[1].update(start="101"),lambda d:d[1].update(end="121"),lambda d:d[1].update(reason="APPROVAL"),lambda d:d[1].update(start=""),lambda d:d[1].update(unit="count")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(horizon="0"))["scopes"][0]["result"])
    def test_inventory(self):
        for s in SPECS:
            for mutation in [lambda d:d[0].update(admin=""),lambda d:d[0].update(complete="no"),lambda d:d[0].update(expected="0"),lambda d:d[0].update(evidence="*")]:
                self.assertEqual(changed(s,0,mutation)["scopes"][0]["status"],"held")
            r=changed(s,1,lambda d:d[0].update(scope=""))
            self.assertFalse(r["summary"]["all_aligned"])
            self.assertTrue(any(x["scope"]=="" and x["status"]=="held" for x in r["scopes"]))
            self.assertEqual(changed(s,1,lambda d:d.append({k:"" for k in d[0]})),json.loads((ROOT/"samples"/(s+".expected.json")).read_text()))
if __name__=="__main__":unittest.main()
