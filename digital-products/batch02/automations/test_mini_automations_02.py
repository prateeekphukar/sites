"""Offline synthetic unit tests for batch 02."""
import io
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
import mini_automations_02 as a

class Tests(unittest.TestCase):
    def test_schema(self):
        report=a.audit_csv(io.StringIO("sku,sku,,qty\nA,A,,3\nB,4\n"),["sku","qty","price"])
        self.assertEqual(report["status"],"issues")
        self.assertEqual(report["duplicate_headers"],["sku"])
        self.assertEqual(report["missing_required"],["price"])
        self.assertEqual(report["blank_header_columns"],[3])
        self.assertEqual(report["first_100_malformed_record_numbers"],[3])
        self.assertEqual(report["blank_cells_by_column_number"],{"3":1})
    def test_valid_schema(self):
        self.assertEqual(a.audit_csv(io.StringIO("name,value\nx,1\n"),["name","value"])["status"],"ok")
    def test_bad_csv(self):
        for value in ("sku,sku\n1,2\n","sku,qty\n1\n"):
            with self.subTest(value=value),self.assertRaises(ValueError): list(a.csv_rows(io.StringIO(value)))
    def test_filenames(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)/"scan";root.mkdir()
            (root/"REPORT.txt").touch()
            (root/"sub").mkdir();(root/"sub/report.txt").touch()
            (root/".report.txt").touch()
            (root/".hidden").mkdir();(root/".hidden/report.txt").touch()
            (Path(tmp)/"outside").mkdir();(Path(tmp)/"outside/report.txt").touch()
            (root/"link").symlink_to(Path(tmp)/"outside",target_is_directory=True)
            shallow=a.filenames(root)
            self.assertEqual(shallow["possible_duplicate_names"],[])
            deep=a.filenames(root,recursive=True)
            self.assertEqual(deep["possible_duplicate_names"],[{"normalized_name":"report.txt","paths":["REPORT.txt","sub/report.txt"]}])
            self.assertEqual(deep["files_checked"],2)
            self.assertEqual(deep["hidden_or_symlink_entries_skipped"],3)
            with self.assertRaises(ValueError): a.filenames(root,True,1)
            with self.assertRaises(ValueError): a.filenames(root/"link",True)
    def test_stock(self):
        base=dict(item="Samples",on_hand="6",reserved="4",on_order="3",reorder_level="5",target="12")
        out=a.stock([dict(base,sku="A"),dict(base,sku="B",on_order="4")])
        self.assertEqual([r["sku"] for r in out["reorder_review"]],["A"])
        self.assertEqual(out["reorder_review"][0]["suggested_units"],7)
        self.assertEqual(out["reorder_review"][0]["immediate_available"],2)
    def test_stock_invalid(self):
        row=dict(sku="A",item="Sample",on_hand="0",reserved="3",on_order="0",reorder_level="2",target="1")
        with self.assertRaises(ValueError): a.stock([row])
        with self.assertRaises(ValueError): a.stock([dict(row,target="3",on_hand="-1")])
        self.assertEqual(a.stock([dict(row,target="3")])["reorder_review"][0]["suggested_units"],6)
        with self.assertRaises(ValueError): a.stock([dict(row,target="3")]*2)
    def test_utm(self):
        row=dict(url="https://example.org/shop?q=x+y&UTM_SOURCE=old#pricing",utm_source="new source",utm_medium="email",utm_campaign="2027 & goals",utm_content="A+B")
        p=urlsplit(a.utm([row])["links"][0]["url"])
        self.assertEqual(p.fragment,"pricing")
        self.assertEqual(parse_qs(p.query),{"q":["x y"],"utm_source":["new source"],"utm_medium":["email"],"utm_campaign":["2027 & goals"],"utm_content":["A+B"]})
    def test_reject_utm(self):
        base=dict(utm_source="x",utm_medium="email",utm_campaign="test")
        for url in ("javascript:alert(1)","ftp://example.org","https://name:pass@example.org","https://example.org:99999","https://","https://example.org/a b","https://example.org\\evil.org"):
            with self.subTest(url=url),self.assertRaises(ValueError): a.utm([dict(base,url=url)])
    def test_timesheets(self):
        r=dict(worker="Synthetic",date="2027-01-15")
        result=a.timesheets([dict(r,entry_id="A",minutes="23"),dict(r,entry_id="B",minutes="7"),dict(r,entry_id="C",minutes="8")],15)
        self.assertEqual([x["rounded_minutes"] for x in result["entries"]],[30,0,15])
        self.assertEqual(result["per_worker"],[dict(worker="Synthetic",exact_minutes=38,rounded_minutes=45,delta_minutes=7)])
        result=a.timesheets([dict(r,entry_id="D",minutes="5")],10)
        self.assertEqual(result["entries"][0]["delta_minutes"],5)
    def test_timesheet_invalid(self):
        r=dict(entry_id="A",worker="Synthetic",date="2027-01-15",minutes="10")
        for updates in ({"minutes":"1441"},{"minutes":"-1"},{"date":"2027-02-30"}):
            with self.subTest(updates=updates),self.assertRaises(ValueError): a.timesheets([dict(r,**updates)])
        with self.assertRaises(ValueError): a.timesheets([r,r])
        with self.assertRaises(ValueError): a.timesheets([r],0)

if __name__=="__main__":unittest.main(verbosity=2)
