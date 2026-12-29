"""Actual stand-alone CLI subprocess regression cases; no real data."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'household-part-reference-evidence-match': ('household_part_reference_evidence_match', ['household-part-reference-evidence-match.allowed.csv', 'household-part-reference-evidence-match.proposals.csv']), 'household-service-visit-task-record-reconcile': ('household_service_visit_task_record_reconcile', ['household-service-visit-task-record-reconcile.required.csv', 'household-service-visit-task-record-reconcile.observations.csv']), 'in-kind-offer-receipt-quantity-reconcile': ('in_kind_offer_receipt_quantity_reconcile', ['in-kind-offer-receipt-quantity-reconcile.offers.csv', 'in-kind-offer-receipt-quantity-reconcile.receipts.csv']), 'in-kind-purpose-disposition-evidence-reconcile': ('in_kind_purpose_disposition_evidence_reconcile', ['in-kind-purpose-disposition-evidence-reconcile.lots.csv', 'in-kind-purpose-disposition-evidence-reconcile.events.csv']), 'utility-bill-period-coverage-audit': ('utility_bill_period_coverage_audit', ['utility-bill-period-coverage-audit.windows.csv', 'utility-bill-period-coverage-audit.bills.csv']), 'utility-bill-line-total-evidence-reconcile': ('utility_bill_line_total_evidence_reconcile', ['utility-bill-line-total-evidence-reconcile.statements.csv', 'utility-bill-line-total-evidence-reconcile.expected.csv', 'utility-bill-line-total-evidence-reconcile.lines.csv'])}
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
    def test_reference(self):
        slug="household-part-reference-evidence-match"
        for fn in [lambda d:d[0].update(reference_version="v9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(proposal_id="")]:
            v=changed(slug,1,fn);self.assertEqual(v["counts"].get("reference_match",0),0)
        v=changed(slug,0,lambda d:d.append(d[0].copy()));self.assertEqual(v["counts"].get("reference_match",0),0)
    def test_visit(self):
        slug="household-service-visit-task-record-reconcile"
        for fn in [lambda d:d[0].update(version="v9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(observed_at="2027-01-01T12:00:01+00:00")]:
            v=changed(slug,1,fn);self.assertEqual(v["documented"],0);self.assertEqual(v["required"],3)
        v=changed(slug,0,lambda d:d[0].update(baseline_id=""));self.assertEqual(v["required"],3);self.assertEqual(v["documented"],0)
        v=changed(slug,0,lambda d:d[0].update(task=""));self.assertEqual(v["required"],2);self.assertIsNone(v["coverage"])
        v=changed(slug,0,lambda d:d.append({k:"" for k in d[0]}));self.assertEqual(v["required"],3)
    def test_offer(self):
        slug="in-kind-offer-receipt-quantity-reconcile"
        for fn in [lambda d:d[0].update(unit="boxes"),lambda d:d[0].update(received_qty="0"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(received_qty="")]:
            v=changed(slug,1,fn);self.assertIsNone(v["lines"][0]["residual_recorded"])
        v=changed(slug,1,lambda d:d[0].update(status="pending"));self.assertEqual(v["lines"][0]["accepted_recorded"],2);self.assertEqual(v["lines"][0]["residual_recorded"],8)
    def test_disposition(self):
        slug="in-kind-purpose-disposition-evidence-reconcile"
        for fn in [lambda d:d[1].update(purpose="OTHER"),lambda d:d[1].update(destination="DEST2"),lambda d:d.append({**d[1],"event_id":"E99","evidence":"e99"}),lambda d:d[1].update(observed_at="2027-01-01T09:00:00+00:00")]:
            v=changed(slug,1,fn);self.assertIsNone(v["lots"][0]["confirmed_received"])
        v=changed(slug,1,lambda d:d.pop(1));self.assertEqual(v["lots"][0]["confirmed_received"],0);self.assertEqual(v["lots"][0]["remaining_recorded"],10)
    def test_period(self):
        slug="utility-bill-period-coverage-audit"
        for fn in [lambda d:d[0].update(end="2026-12-01"),lambda d:d[0].update(version="v9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(start="2026-11-30")]:
            v=changed(slug,1,fn);self.assertIsNone(v["periods"][0]["covered_union_days"])
        v=changed(slug,1,lambda d:d[1].update(start="2026-12-02",end="2026-12-03"));self.assertEqual(v["periods"][0]["covered_union_days"],6);self.assertEqual(v["periods"][0]["overlaps"][0]["days"],1)
    def test_total(self):
        slug="utility-bill-line-total-evidence-reconcile"
        for fn in [lambda d:d[2].update(amount_minor=""),lambda d:d.append(d[0].copy()),lambda d:d[0].update(currency="EUR"),lambda d:d[0].update(category="C-X")]:
            v=changed(slug,2,fn);self.assertIsNone(v["statements"][0]["difference_minor"]);self.assertEqual(v["statements"][0]["required"],3)
        v=changed(slug,1,lambda d:d[0].update(line_admin=""));self.assertEqual(v["statements"][0]["required"],3);self.assertEqual(v["statements"][0]["verified_required"],2)
        v=changed(slug,1,lambda d:d[0].update(line_key=""));self.assertEqual(v["statements"][0]["required"],2);self.assertIsNone(v["statements"][0]["coverage"])
        v=changed(slug,1,lambda d:[x.update(required="no") for x in d]);self.assertIsNone(v["statements"][0]["coverage"]);self.assertIsNone(v["statements"][0]["sum_minor"])
if __name__=="__main__":unittest.main()
