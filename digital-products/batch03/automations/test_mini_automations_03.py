import tempfile,unittest
from pathlib import Path
from datetime import date
import mini_automations_03 as a

class Tests(unittest.TestCase):
    def test_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)/"root";root.mkdir()
            (root/"ok.md").write_text("linked")
            (root/"one.md").write_text("[ok](ok.md) [missing](missing.md) [up](../outside.md) [ext](https://example.org) [frag](#a)\n```md\n[hidden](no.md)\n```\n[symlink](alias.md)")
            (Path(tmp)/"outside.md").write_text("outside")
            (root/"alias.md").symlink_to(Path(tmp)/"outside.md")
            (root/".secret.md").write_text("[leak](missing.md)")
            out=a.links(root)
            self.assertEqual(out["markdown_files"],2)
            self.assertEqual(out["relative_links_checked"],4)
            self.assertEqual([r["status"] for r in out["issues"]],["missing","outside_root","hidden_or_symlink_target"])
            with self.assertRaises(ValueError):a.links(root,1)
    def test_encoded_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"My Doc.md").write_text("[link](<My Doc.md>) [encoded](My%20Doc.md) [absolute](/etc/passwd)")
            out=a.links(root)
            self.assertEqual(out["relative_links_checked"],3)
            self.assertEqual([x["status"] for x in out["issues"]],["absolute_or_invalid"])
    def test_calendar(self):
        row=dict(event_id="E1",start_utc="2027-01-15T09:00:00Z",end_utc="2027-01-15T09:30:00Z",summary="Plan, review;"+"é"*80,description="Line 1\nLine 2")
        result=a.calendar_ics([row],a.utc("2027-01-14T12:00:00Z"))
        self.assertTrue(result.endswith("END:VCALENDAR\r\n"))
        self.assertTrue(all(len(x.encode())<=75 for x in result.split("\r\n")))
        unfolded=result.replace("\r\n ","")
        self.assertIn("DTSTART:20270115T090000Z",unfolded)
        self.assertIn("SUMMARY:Plan\\, review\\;"+"é"*80,unfolded)
        self.assertIn("DESCRIPTION:Line 1\\nLine 2",unfolded)
    def test_cal_invalid(self):
        r=dict(event_id="E",start_utc="2027-01-15T09:00:00Z",end_utc="2027-01-15T09:30:00Z",summary="Synthetic")
        stamp=a.utc("2027-01-14T12:00:00Z")
        with self.assertRaises(ValueError):a.calendar_ics([r,r],stamp)
        with self.assertRaises(ValueError):a.calendar_ics([dict(r,end_utc=r["start_utc"])],stamp)
        with self.assertRaises(ValueError):a.utc("2027-01-15T09:00:00+05:30")
    def test_reconcile(self):
        r=dict(date="2027-01-15",amount="15.00",currency="INR")
        receipts=[dict(r,receipt_id="R1"),dict(r,receipt_id="R2",amount="20"),dict(r,receipt_id="R3",amount="20"),dict(r,receipt_id="R4",amount="5")]
        tx=[dict(r,transaction_id="T1"),dict(r,transaction_id="T2",amount="20"),dict(r,transaction_id="T3",amount="5",currency="USD")]
        result=a.reconciliation(receipts,tx)
        self.assertEqual(len(result["exact_candidates"]),1)
        self.assertEqual(result["ambiguous"][0]["receipt_ids"],["R2","R3"])
        self.assertEqual(result["receipts_without_match"][0]["receipt_ids"],["R4"])
        self.assertEqual(result["transactions_without_match"][0]["transaction_ids"],["T3"])
    def test_reconcile_invalid(self):
        r=dict(date="2027-01-15",amount="15",currency="INR",receipt_id="R1")
        with self.assertRaises(ValueError):a.reconciliation([r,r],[])
        for value in ("NaN","0.001","-5","0"):
            with self.subTest(value=value),self.assertRaises(ValueError):a.reconciliation([dict(r,amount=value)],[])
    def test_backlog(self):
        base=dict(sku="X",ordered_units="10",shipped_units="6",due="2027-01-14")
        rows=[dict(base,order_id="A"),dict(base,order_id="B",due="2027-01-15"),dict(base,order_id="C",shipped_units="10")]
        out=a.backlog(rows,date(2027,1,15))
        self.assertEqual(out["remaining_by_sku"],{"X":8});self.assertEqual([x["overdue"] for x in out["backlog"]],[True,False])
    def test_backlog_invalid(self):
        r=dict(sku="X",order_id="A",ordered_units="10",shipped_units="11",due="2027-01-15")
        with self.assertRaises(ValueError):a.backlog([r],date(2027,1,15))
        with self.assertRaises(ValueError):a.backlog([dict(r,shipped_units="0")]*2,date(2027,1,15))
    def test_digest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);a1=root/"a.md";b=root/"b.md";c=root/"c.md"
            a1.write_text("---\ndate: 2027-01-09\nprivate: secret\n---\n- [ ] open task\n- [x] done task\n```\n- [x] not a task\n```")
            b.write_text("---\ndate: 2027-01-08\n---\n- [ ] outside")
            c.write_text("# No date")
            out=a.digest([a1,b,c],date(2027,1,15))
            self.assertEqual(out["totals"]["open_tasks"],1);self.assertEqual(out["totals"]["done_tasks"],1)
            self.assertEqual([x["reason"] for x in out["skipped"]],["outside_week","missing_date"])
            self.assertNotIn("secret",str(out));self.assertNotIn("done task",str(out))
    def test_digest_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);note=root/"a.md";note.write_text("---\ndate: 2027-01-10")
            with self.assertRaises(ValueError):a.digest([note],date(2027,1,15))
            alias=root/"b.md";alias.symlink_to(note)
            with self.assertRaises(ValueError):a.digest([alias],date(2027,1,15))
if __name__=="__main__":unittest.main(verbosity=2)
