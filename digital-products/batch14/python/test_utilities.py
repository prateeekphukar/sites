"""Actual stand-alone CLI subprocess regression cases; no real data."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'trip-expense-explicit-share-reconcile': ('trip_expense_explicit_share_reconcile', ['trip-expense-explicit-share-reconcile.expenses.csv', 'trip-expense-explicit-share-reconcile.shares.csv']), 'trip-settlement-record-balance-reconcile': ('trip_settlement_record_balance_reconcile', ['trip-settlement-record-balance-reconcile.opening.csv', 'trip-settlement-record-balance-reconcile.transfers.csv']), 'book-edition-copy-identity-reconcile': ('book_edition_copy_identity_reconcile', ['book-edition-copy-identity-reconcile.editions.csv', 'book-edition-copy-identity-reconcile.copies.csv']), 'book-series-volume-ownership-coverage': ('book_series_volume_ownership_coverage', ['book-series-volume-ownership-coverage.volumes.csv', 'book-series-volume-ownership-coverage.copies.csv']), 'scan-page-order-completeness-reconcile': ('scan_page_order_completeness_reconcile', ['scan-page-order-completeness-reconcile.documents.csv', 'scan-page-order-completeness-reconcile.pages.csv']), 'scan-index-field-evidence-comparison': ('scan_index_field_evidence_comparison', ['scan-index-field-evidence-comparison.baseline.csv', 'scan-index-field-evidence-comparison.captures.csv'])}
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
    def test_expense(self):
        slug="trip-expense-explicit-share-reconcile"
        for mutation in [lambda d:d.append(d[0].copy()),lambda d:d[0].update(currency="EUR"),lambda d:d[0].update(share_minor=""),lambda d:d[0].update(version="v9"),lambda d:d.pop(2)]:
            v=changed(slug,1,mutation);self.assertEqual(v["recorded_net"],[]);self.assertNotEqual(v["expenses"][0]["status"],"aligned")
    def test_transfer(self):
        slug="trip-settlement-record-balance-reconcile"
        v=changed(slug,0,lambda d:d[0].update(opening_minor="91"));self.assertFalse(v["opening_valid"]);self.assertEqual(v["balances"],{})
        for mutation in [lambda d:d.append(d[0].copy()),lambda d:d[0].update(minor="0"),lambda d:d[0].update(at="2027-01-01T12:00:01+00:00")]:
            v=changed(slug,1,mutation);self.assertEqual(v["balances"],{"P1":90,"P2":-90,"P3":0})
    def test_identity(self):
        slug="book-edition-copy-identity-reconcile"
        for mutation in [lambda d:d.append(d[0].copy()),lambda d:d[0].update(isbn="9780306406158"),lambda d:d[0].update(state="unknown")]:
            v=changed(slug,1,mutation);self.assertEqual(v["owned_by_edition"],{"ED1":1})
    def test_series(self):
        slug="book-series-volume-ownership-coverage"
        v=changed(slug,1,lambda d:d[1].update(copy_id="C1"));self.assertEqual(v["covered"],0)
        v=changed(slug,0,lambda d:[x.update(required="no") for x in d]);self.assertIsNone(v["coverage"]);self.assertFalse(v["all_aligned"])
        v=changed(slug,1,lambda d:d[0].update(version="v9"));self.assertEqual(v["covered"],0)
        v=changed(slug,0,lambda d:d[1].update(version="v9"));self.assertEqual(v["covered"],0)
    def test_scan_order(self):
        slug="scan-page-order-completeness-reconcile"
        for mutation in [lambda d:d.pop(0),lambda d:d[0].update(exported_position="4"),lambda d:d[0].update(source_ordinal="2"),lambda d:d[0].update(revision="v9")]:
            v=changed(slug,1,mutation);self.assertNotEqual(v["documents"][0]["status"],"aligned")
    def test_index(self):
        slug="scan-index-field-evidence-comparison"
        v=changed(slug,1,lambda d:d[1].update(capture_state="unknown"));self.assertEqual(v["matched"],1);self.assertEqual(v["required"],3)
        v=changed(slug,1,lambda d:d[0].update(captured_value="ab"));self.assertEqual(v["matched"],1)
        v=changed(slug,1,lambda d:d.append(d[0].copy()));self.assertEqual(v["matched"],1)
if __name__=="__main__":unittest.main()
