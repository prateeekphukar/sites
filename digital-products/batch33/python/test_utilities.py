"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'return-order-discount-largest-remainder-audit': ('return_order_discount_largest_remainder_audit', ['return-order-discount-largest-remainder-audit.authorities.csv', 'return-order-discount-largest-remainder-audit.records.csv']), 'return-partial-quantity-cumulative-minor-unit-allocation': ('return_partial_quantity_cumulative_minor_unit_allocation', ['return-partial-quantity-cumulative-minor-unit-allocation.authorities.csv', 'return-partial-quantity-cumulative-minor-unit-allocation.records.csv']), 'return-split-tender-origin-cap-audit': ('return_split_tender_origin_cap_audit', ['return-split-tender-origin-cap-audit.authorities.csv', 'return-split-tender-origin-cap-audit.records.csv']), 'return-linked-ledger-compensation-reference-audit': ('return_linked_ledger_compensation_reference_audit', ['return-linked-ledger-compensation-reference-audit.authorities.csv', 'return-linked-ledger-compensation-reference-audit.records.csv']), 'return-original-sale-cohort-unit-rate-reconcile': ('return_original_sale_cohort_unit_rate_reconcile', ['return-original-sale-cohort-unit-rate-reconcile.authorities.csv', 'return-original-sale-cohort-unit-rate-reconcile.records.csv']), 'return-cash-versus-noncash-recovery-reconcile': ('return_cash_versus_noncash_recovery_reconcile', ['return-cash-versus-noncash-recovery-reconcile.authorities.csv', 'return-cash-versus-noncash-recovery-reconcile.records.csv'])}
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
    def test_discount(self):
        s="return-order-discount-largest-remainder-audit"
        r=changed(s,1,lambda d:(d[0].update(claimed_discount="1"),d[2].update(claimed_discount="0")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["claimed_total"]),("aligned",2))
        r=changed(s,1,lambda d:(d[0].update(priority="3"),d[2].update(priority="1")))["scopes"][0]
        self.assertEqual((r["status"],[x["allocation"] for x in r["result"]["lines"]]),("aligned",[0,1,1]))
        with tempfile.TemporaryDirectory() as td:
            paths=[]
            for index,name in enumerate(SPECS[s][1]):
                with (ROOT/"samples"/name).open(newline="") as f:
                    rd=csv.DictReader(f);data=list(rd);fields=rd.fieldnames
                if index==0:data[0].update(discount="7")
                else:
                    for row,g,c in zip(data,["100","200","300"],["1","2","4"]):row.update(gross=g,claimed_discount=c)
                path=Path(td)/name
                with path.open("w",newline="") as f:
                    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(data)
                paths.append(path)
            rr=invoke(s,paths);self.assertEqual(rr.returncode,0,rr.stderr)
            r=json.loads(rr.stdout)["scopes"][0]
            self.assertEqual((r["status"],[x["allocation"] for x in r["result"]["lines"]]),("aligned",[1,2,4]))
        for mutation in [lambda d:d[0].update(priority="2"),lambda d:d[0].update(line="B"),lambda d:d[0].update(unit="V"),lambda d:d[0].update(gross=""),lambda d:d[0].update(claimed_discount="101")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(discount="301"))["scopes"][0]["result"])
    def test_partial(self):
        s="return-partial-quantity-cumulative-minor-unit-allocation"
        r=changed(s,1,lambda d:d[1].update(claimed_amount="67"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["residual"]),("aligned",0))
        r=changed(s,1,lambda d:d[1].update(returned_qty="1",claimed_amount="33"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["residual"]),("aligned",34))
        r=changed(s,1,lambda d:d[0].update(returned_qty="0",claimed_amount="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["allocated_total"]),("aligned",66))
        for mutation in [lambda d:d[1].update(returned_qty="3"),lambda d:d[1].update(sequence="1"),lambda d:d[1].update(observed_at="2027-01-01T09:30:00+00:00"),lambda d:d[1].update(unit="V"),lambda d:d[1].update(returned_qty="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_tender(self):
        s="return-split-tender-origin-cap-audit"
        r=changed(s,1,lambda d:(d[0].update(later_recorded="10"),d[1].update(later_recorded="20")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["pooled_later_recorded"]),("aligned",30))
        r=changed(s,1,lambda d:d[0].update(later_recorded="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[1].update(later_recorded="50"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["pooled_fits"]),("held",False))
        for mutation in [lambda d:d[0].update(prior_settled="61"),lambda d:d[1].update(tender="T1"),lambda d:d[1].update(unit="V"),lambda d:d[1].update(later_recorded="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_compensation(self):
        s="return-linked-ledger-compensation-reference-audit"
        r=changed(s,1,lambda d:(d[0].update(claimed_net="100"),d[1].update(claimed_net="20")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["net_total"]),("aligned",120))
        r=changed(s,1,lambda d:d[2].update(linked_alias="S1"))["scopes"][0]
        self.assertEqual((r["status"],[x["net"] for x in r["result"]["settled"]]),("aligned",[60,60]))
        for mutation in [lambda d:d[2].update(linked_alias="X"),lambda d:d[2].update(amount="61"),lambda d:d[2].update(sequence="2"),lambda d:d[2].update(entry_alias="S1"),lambda d:d[2].update(amount="0"),lambda d:d[2].update(unit="V")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertEqual(changed(s,0,lambda d:d[0].update(claimed_total="121"))["scopes"][0]["status"],"held")
    def test_cohort(self):
        s="return-original-sale-cohort-unit-rate-reconcile"
        r=changed(s,0,lambda d:d[0].update(cutoff_day="40",claimed_returned="3",claimed_rate_bps="3750"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["cohort_returned_after_cutoff"]),("aligned",0))
        r=changed(s,0,lambda d:d[0].update(start="9",end="10",claimed_sold="0",claimed_returned="0",claimed_rate_bps=""))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["rate_bps"]),("aligned",None))
        r=changed(s,0,lambda d:d[0].update(claimed_rate_bps="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["rate_bps"]),("held",2500))
        r=changed(s,1,lambda d:d[0].update(return_day="30"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(return_day="4"),lambda d:d[0].update(returned_qty="6"),lambda d:d[0].update(order_alias="B"),lambda d:d[0].update(return_receipt="obs-B"),lambda d:d[0].update(returned_qty="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(cutoff_day="9"))["scopes"][0]["result"])
    def test_cash(self):
        s="return-cash-versus-noncash-recovery-reconcile"
        r=changed(s,1,lambda d:d[0].update(claimed_cash="1250"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(noncash_recovery="0",claimed_cash="1250",claimed_adjusted="1250"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["cash"]),("aligned",1250))
        r=changed(s,1,lambda d:d[0].update(refund="0",freight="0",processing="0",claimed_cash="-50",claimed_adjusted="-450"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["adjusted_hypothetical"]),("aligned",-450))
        for mutation in [lambda d:d[0].update(noncash_recovery=""),lambda d:d[0].update(refund="-1"),lambda d:d[0].update(received_cash_credit="1000001"),lambda d:d[0].update(claimed_cash="1.0"),lambda d:d[0].update(unit="V")]:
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
