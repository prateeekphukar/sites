"""Synthetic unit tests for five independently executable scripts."""
import csv
import hashlib
import io
import os
from pathlib import Path
import tempfile
import unittest

import csv_group_summary
import csv_snapshot_diff
import file_sha256_manifest
import jsonl_error_summary
import travel_transfer_buffer

BASE = Path(__file__).resolve().parent


def reader(data):
    return csv.DictReader(io.StringIO(data))


class Travel(unittest.TestCase):
    def test_synthetic(self):
        with (BASE/"samples/transfers.csv").open() as f:
            result = travel_transfer_buffer.evaluate(csv.DictReader(f))
        self.assertEqual([x["observed_slack_minutes"] for x in result["transfers"]], [-5, None, 0])
        self.assertEqual(result["short_observed"], 1)
        self.assertEqual(result["observations_missing"], 1)

    def test_offset_required(self):
        with self.assertRaises(ValueError):
            travel_transfer_buffer.instant("2027-01-01T10:00:00")

    def test_subminute_shortfall(self):
        row = {"transfer_id":"T","planned_arrival":"2027-01-01T09:00:01Z",
               "actual_arrival":"","next_departure":"2027-01-01T10:00:00Z","minimum_minutes":"60"}
        self.assertEqual(travel_transfer_buffer.evaluate([row])["transfers"][0]["planned_slack_minutes"], -1)

    def test_duplicate_rejected(self):
        row = {"transfer_id":"T","planned_arrival":"2027-01-01T09:00:00Z",
               "actual_arrival":"","next_departure":"2027-01-01T10:00:00Z","minimum_minutes":"60"}
        with self.assertRaises(ValueError):
            travel_transfer_buffer.evaluate([row,row])


class Logs(unittest.TestCase):
    def test_synthetic(self):
        with (BASE/"samples/app-log.jsonl").open("rb") as f:
            result = jsonl_error_summary.summarize(f)
        self.assertEqual(result["error_categories"], {"dependency":1,"timeout":1,"unknown":1})
        self.assertEqual(result["malformed"], 1)
        self.assertEqual(result["levels"]["WARNING"], 1)

    def test_no_secret_echo(self):
        result = jsonl_error_summary.summarize(io.BytesIO(b'{"level":"SECRET-RAW","category":"token=SECRET-RAW","message":"SECRET-RAW"}\n{"level":"ERROR","category":"SECRET-RAW"}\n'))
        self.assertNotIn("SECRET-RAW", repr(result))
        self.assertEqual(result["error_categories"], {"unknown":1})

    def test_limit(self):
        with self.assertRaises(ValueError):
            jsonl_error_summary.summarize(io.BytesIO(b"x"*(jsonl_error_summary.MAX_LINE+1)))


class Snapshot(unittest.TestCase):
    def test_synthetic(self):
        with (BASE/"samples/before.csv").open() as a, (BASE/"samples/after.csv").open() as b:
            result = csv_snapshot_diff.compare(csv.DictReader(a),csv.DictReader(b),"sku",["price","status"],True)
        self.assertEqual((result["added"],result["removed"],result["changed"],result["unchanged"],result["ambiguous_keys"]),(1,1,1,1,1))
        self.assertEqual(result["keys"]["changed"],["002"])
        self.assertEqual(result["changed_fields"],{"price":1,"status":1})

    def test_hidden_keys(self):
        result = csv_snapshot_diff.compare(reader("id,val\nprivate,1\n"),reader("id,val\nprivate,2\n"),"id",["val"])
        self.assertNotIn("private",repr(result))

    def test_duplicate_not_false_removal(self):
        result = csv_snapshot_diff.compare(reader("id,val\nx,1\nx,2\n"),reader("id,val\n"),"id",["val"])
        self.assertEqual((result["removed"],result["ambiguous_keys"]),(0,1))

    def test_blank_and_bad_rows(self):
        result = csv_snapshot_diff.compare(reader("id,val\n,1\n"),reader("id,val\n"),"id",["val"])
        self.assertEqual(result["blank_keys_before"],1)
        with self.assertRaises(ValueError):
            csv_snapshot_diff.compare(reader("id,val\nx\n"),reader("id,val\n"),"id",["val"])


@unittest.skipUnless(os.name=="posix" and hasattr(os,"O_NOFOLLOW"),"POSIX-only descriptor safety")
class FileManifest(unittest.TestCase):
    def test_hash_sorted(self):
        result = file_sha256_manifest.manifest(BASE/"samples/manifest-demo")
        self.assertEqual([r["path"] for r in result["files"]],["alpha.txt","report.txt"])
        self.assertEqual(result["files"][0]["sha256"],hashlib.sha256((BASE/"samples/manifest-demo/alpha.txt").read_bytes()).hexdigest())

    def test_hidden_symlink_outside(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)/"root";root.mkdir()
            outside=Path(tmp)/"outside.txt";outside.write_text("private")
            (root/"visible.txt").write_text("demo")
            (root/".hidden").write_text("private")
            (root/"link.txt").symlink_to(outside)
            result=file_sha256_manifest.manifest(root)
            self.assertEqual([r["path"] for r in result["files"]],["visible.txt"])
            self.assertEqual(result["skipped_entries"],2)

    def test_symlink_root_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)/"real";folder.mkdir()
            link=Path(tmp)/"link";link.symlink_to(folder,target_is_directory=True)
            with self.assertRaises(OSError):
                file_sha256_manifest.manifest(link)

    def test_byte_cap(self):
        with self.assertRaises(ValueError):
            file_sha256_manifest.manifest(BASE/"samples/manifest-demo",max_bytes=1)


class GroupSummary(unittest.TestCase):
    def test_synthetic(self):
        with (BASE/"samples/grouped.csv").open() as f:
            result=csv_group_summary.summarize(csv.DictReader(f),["category","currency"],"amount")
        self.assertEqual(result["excluded_blank_amounts"],1)
        self.assertEqual([r["sum"] for r in result["groups"]],["80.50","7.30","-1.00"])

    def test_exact_decimal(self):
        result=csv_group_summary.summarize(reader("group,value\nx,0.1\nx,0.2\n"),["group"],"value")
        self.assertEqual(result["groups"][0]["sum"],"0.3")

    def test_nonfinite_scientific_rejected(self):
        for val in ("NaN","Infinity","2e3","=1+2"):
            with self.subTest(val=val), self.assertRaises(ValueError):
                csv_group_summary.summarize(reader("group,value\nx,"+val+"\n"),["group"],"value")

    def test_malformed_row_rejected(self):
        with self.assertRaises(ValueError):
            csv_group_summary.summarize(reader("group,value\nx,1,extra\n"),["group"],"value")


if __name__=="__main__":
    unittest.main()
