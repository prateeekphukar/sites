"""Actual stand-alone CLI subprocess regression cases; no real data."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'renovation-room-finish-selection-order-reconcile': ('renovation_room_finish_selection_order_reconcile', ['renovation-room-finish-selection-order-reconcile.required.csv', 'renovation-room-finish-selection-order-reconcile.observations.csv']), 'renovation-room-finish-allowance-reconcile': ('renovation_room_finish_allowance_reconcile', ['renovation-room-finish-allowance-reconcile.rooms.csv', 'renovation-room-finish-allowance-reconcile.required.csv', 'renovation-room-finish-allowance-reconcile.observations.csv']), 'craft-market-booth-session-assignment-audit': ('craft_market_booth_session_assignment_audit', ['craft-market-booth-session-assignment-audit.required.csv', 'craft-market-booth-session-assignment-audit.observations.csv']), 'craft-market-stock-carryback-reconcile': ('craft_market_stock_carryback_reconcile', ['craft-market-stock-carryback-reconcile.stock.csv', 'craft-market-stock-carryback-reconcile.dispositions.csv']), 'library-physical-copy-loan-interval-audit': ('library_physical_copy_loan_interval_audit', ['library-physical-copy-loan-interval-audit.copies.csv', 'library-physical-copy-loan-interval-audit.loans.csv']), 'library-renewal-due-date-chain-audit': ('library_renewal_due_date_chain_audit', ['library-renewal-due-date-chain-audit.loans.csv', 'library-renewal-due-date-chain-audit.required.csv', 'library-renewal-due-date-chain-audit.observations.csv'])}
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
    def test_selection(self):
        slug="renovation-room-finish-selection-order-reconcile"
        for fn in [lambda d:d[0].update(finish_alias="COLOR-X"),lambda d:d[0].update(unit="UNIT-X"),lambda d:d[0].update(observed_qty=""),lambda d:d.append(d[0].copy()),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,1,fn);self.assertEqual(v["matched"],1);self.assertEqual(v["required"],4)
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["required"],4);self.assertEqual(v["matched"],1)
        v=changed(slug,0,lambda d:d[0].update(sample_id=""));self.assertEqual(v["required"],3);self.assertIsNone(v["coverage"])
        v=changed(slug,1,lambda d:d[0].update(state="canceled"));self.assertEqual(v["matched"],1);self.assertEqual(v["selections"][0]["status"],"recorded_canceled")
    def test_allowance(self):
        slug="renovation-room-finish-allowance-reconcile"
        for fn in [lambda d:d[0].update(currency="CUR-X"),lambda d:d[0].update(chosen_amount=""),lambda d:d[0].update(chosen_amount="-1"),lambda d:d[0].update(chosen_amount="1.001"),lambda d:d.append(d[0].copy())]:
            v=changed(slug,2,fn);self.assertIsNone(v["rooms"][0]["difference_cents"])
        v=changed(slug,0,lambda d:d[0].update(expected_line_count="3"));self.assertIsNone(v["rooms"][0]["difference_cents"])
        v=changed(slug,1,lambda d:d[0].update(line_admin=""));self.assertEqual(v["rooms"][0]["known_keys"],2);self.assertEqual(v["rooms"][0]["compared"],1)
        v=changed(slug,2,lambda d:d[0].update(chosen_amount="0"));self.assertEqual(v["rooms"][0]["difference_cents"],-1000)
    def test_booth(self):
        slug="craft-market-booth-session-assignment-audit"
        for fn in [lambda d:d[0].update(layout_revision="v9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00"),lambda d:d[0].update(vendor_alias="V9")]:
            v=changed(slug,1,fn);self.assertEqual(v["matched_assigned"],1)
        v=changed(slug,1,lambda d:d[1].update(vendor_alias="V1",state="assigned"));self.assertEqual(v["matched_assigned"],1);self.assertEqual(v["slots"][0]["status"],"hold_competing_observed_vendor")
        v=changed(slug,0,lambda d:d[1].update(vendor_alias="V1"));self.assertEqual(v["matched_assigned"],1)
        v=changed(slug,0,lambda d:d[0].update(slot_capacity="2"));self.assertEqual(v["matched_assigned"],1)
        v=changed(slug,0,lambda d:d[0].update(slot_admin=""));self.assertEqual(v["required_slots"],4);self.assertEqual(v["matched_assigned"],1)
    def test_carryback(self):
        slug="craft-market-stock-carryback-reconcile"
        for fn in [lambda d:d[0].update(count=""),lambda d:d[0].update(count="-1"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(category="unknown"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,1,fn);self.assertIsNone(v["stock_lines"][0]["calculated_carryback"])
        v=changed(slug,0,lambda d:d[1].update(no_dispositions_affirmed="no"));self.assertIsNone(v["stock_lines"][1]["recorded_dispositions"])
        v=changed(slug,1,lambda d:d[0].update(count="0"));self.assertEqual(v["stock_lines"][0]["difference"],5)
    def test_loan(self):
        slug="library-physical-copy-loan-interval-audit"
        for fn in [lambda d:d[0].update(return_date=""),lambda d:d[0].update(return_date="2026-11-30"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(checkout_date="2027-01-01"),lambda d:d[0].update(revision="v9")]:
            v=changed(slug,1,fn);self.assertLess(v["copies"][0]["recorded_intervals"],2)
        v=changed(slug,1,lambda d:d[0].update(return_date="2026-12-06"));self.assertEqual(v["copies"][0]["overlap_pairs"],[["L1","L2"]]);self.assertEqual(v["copies"][0]["recorded_intervals"],0)
        v=changed(slug,1,lambda d:d[0].update(loan_admin=""));self.assertEqual(v["copies"][0]["required_loans"],2);self.assertEqual(v["copies"][0]["recorded_intervals"],1)
        v=changed(slug,1,lambda d:d[0].update(loan_id=""));self.assertEqual(v["copies"][0]["required_loans"],1);self.assertIsNone(v["copies"][0]["coverage"])
    def test_renewal(self):
        slug="library-renewal-due-date-chain-audit"
        for fn in [lambda d:d[0].update(new_due="2027-02-01"),lambda d:d[1].update(new_due="2027-02-11"),lambda d:d[1].update(prior_due="2027-02-01"),lambda d:d[1].update(observed_at=d[0]["observed_at"]),lambda d:d.append(d[0].copy())]:
            v=changed(slug,2,fn);self.assertIsNone(v["loans"][0]["calculated_final_due"])
        v=changed(slug,1,lambda d:d[0].update(attempt_admin=""));self.assertEqual(v["loans"][0]["required_attempts"],3);self.assertIsNone(v["loans"][0]["calculated_final_due"])
        v=changed(slug,0,lambda d:d[1].update(no_renewals_affirmed="no"));self.assertIsNone(v["loans"][1]["calculated_final_due"])
        v=changed(slug,1,lambda d:d[1].update(position="1"));self.assertIsNone(v["loans"][0]["calculated_final_due"])
if __name__=="__main__":unittest.main()
