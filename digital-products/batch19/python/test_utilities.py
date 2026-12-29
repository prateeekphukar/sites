"""Actual stand-alone CLI subprocess regression cases; no real data."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'catalog-channel-variant-key-crosswalk': ('catalog_channel_variant_key_crosswalk', ['catalog-channel-variant-key-crosswalk.required.csv', 'catalog-channel-variant-key-crosswalk.observations.csv']), 'catalog-channel-price-snapshot-reconcile': ('catalog_channel_price_snapshot_reconcile', ['catalog-channel-price-snapshot-reconcile.expected.csv', 'catalog-channel-price-snapshot-reconcile.observations.csv']), 'rental-turnover-window-task-time-evidence': ('rental_turnover_window_task_time_evidence', ['rental-turnover-window-task-time-evidence.windows.csv', 'rental-turnover-window-task-time-evidence.tasks.csv', 'rental-turnover-window-task-time-evidence.observations.csv']), 'rental-linen-state-count-reconcile': ('rental_linen_state_count_reconcile', ['rental-linen-state-count-reconcile.snapshots.csv', 'rental-linen-state-count-reconcile.buckets.csv']), 'newsletter-issue-block-order-evidence': ('newsletter_issue_block_order_evidence', ['newsletter-issue-block-order-evidence.required.csv', 'newsletter-issue-block-order-evidence.observations.csv']), 'newsletter-link-slot-destination-reconcile': ('newsletter_link_slot_destination_reconcile', ['newsletter-link-slot-destination-reconcile.required.csv', 'newsletter-link-slot-destination-reconcile.observations.csv'])}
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
    def test_crosswalk(self):
        slug="catalog-channel-variant-key-crosswalk"
        v=changed(slug,1,lambda d:d[1].update(external_variant_alias="EXT9"));self.assertEqual(v["mapped"],3)
        for fn in [lambda d:d[2].update(revision="v9"),lambda d:d.append(d[2].copy()),lambda d:d[2].update(listing_alias=""),lambda d:d[2].update(observed_at="2027-01-01T12:00:01+00:00"),lambda d:d[2].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,1,fn);self.assertEqual(v["mapped"],0)
        v=changed(slug,0,lambda d:d[2].update(baseline_admin=""));self.assertEqual(v["required"],4);self.assertEqual(v["mapped"],0)
        v=changed(slug,0,lambda d:d[2].update(market=""));self.assertEqual(v["required"],3);self.assertIsNone(v["coverage"])
    def test_price(self):
        slug="catalog-channel-price-snapshot-reconcile"
        for fn in [lambda d:d[0].update(currency="EUR"),lambda d:d[0].update(basis="OTHER"),lambda d:d[0].update(snapshot_at="2027-01-01T11:59:59+00:00"),lambda d:d[0].update(observed_minor=""),lambda d:d.append(d[0].copy())]:
            v=changed(slug,1,fn);self.assertEqual(v["compared"],2)
        v=changed(slug,1,lambda d:d[0].update(observed_minor="0"));self.assertEqual(v["snapshots"][0]["difference_minor"],-100);self.assertEqual(v["compared"],3)
        v=changed(slug,0,lambda d:d[0].update(expectation_admin=""));self.assertEqual(v["required"],4);self.assertEqual(v["compared"],2)
    def test_turnover(self):
        slug="rental-turnover-window-task-time-evidence"
        v=changed(slug,2,lambda d:d[1].update(start="2027-01-01T09:00:00+00:00",end="2027-01-01T10:00:00+00:00"));self.assertEqual(v["turnovers"][0]["status"],"documented_set");self.assertEqual(v["turnovers"][0]["task_seconds_total"],"12600.000000")
        for fn in [lambda d:d[2].update(start=d[2]["end"]),lambda d:d[2].update(start="2027-01-01T07:59:59+00:00"),lambda d:d.append(d[2].copy()),lambda d:d[2].update(resource="R9"),lambda d:d[2].update(revision="v9")]:
            v=changed(slug,2,fn);self.assertEqual(v["turnovers"][0]["recorded"],0);self.assertIsNone(v["turnovers"][0]["task_seconds_total"])
        v=changed(slug,1,lambda d:d[2].update(task_admin=""));self.assertEqual(v["turnovers"][0]["required"],3);self.assertEqual(v["turnovers"][0]["recorded"],0)
    def test_linen(self):
        slug="rental-linen-state-count-reconcile"
        for fn in [lambda d:d[3].update(count=""),lambda d:d.append(d[0].copy()),lambda d:d[0].update(unit="sets"),lambda d:d[0].update(bucket="unknown")]:
            v=changed(slug,1,fn);self.assertIsNone(v["snapshots"][0]["difference"])
        v=changed(slug,1,lambda d:d[0].update(count="0"));self.assertEqual(v["snapshots"][0]["difference"],-4);self.assertEqual(v["snapshots"][0]["recorded_buckets"],4)
        v=changed(slug,0,lambda d:d[0].update(snapshot_admin=""));self.assertEqual(v["snapshots"][0]["required_buckets"],4);self.assertIsNone(v["snapshots"][0]["bucket_sum"])
        v=changed(slug,0,lambda d:d[0].update(snapshot=""));self.assertEqual(v["snapshots"][0]["required_buckets"],0);self.assertEqual(v["snapshots"][1]["required_buckets"],0)
        v=changed(slug,0,lambda d:d[1].update(revision="v9"));self.assertIsNone(v["snapshots"][0]["bucket_sum"]);self.assertIsNone(v["snapshots"][1]["bucket_sum"])
    def test_blocks(self):
        slug="newsletter-issue-block-order-evidence"
        for fn in [lambda d:d[0].update(ordinal="3"),lambda d:d[0].update(role="OTHER"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(version="v9")]:
            v=changed(slug,1,fn);self.assertEqual(v["matched"],0)
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["required"],3);self.assertEqual(v["matched"],0)
        v=changed(slug,0,lambda d:d[0].update(block=""));self.assertEqual(v["required"],2);self.assertIsNone(v["coverage"])
    def test_links(self):
        slug="newsletter-link-slot-destination-reconcile"
        for fn in [lambda d:d[0].update(target_alias="target-a"),lambda d:d[0].update(purpose="OTHER"),lambda d:d[0].update(version="v9"),lambda d:d.append(d[0].copy())]:
            v=changed(slug,1,fn);self.assertEqual(v["matched"],0)
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["required"],3);self.assertEqual(v["matched"],0)
        v=changed(slug,0,lambda d:d[0].update(slot=""));self.assertEqual(v["required"],2);self.assertIsNone(v["coverage"])
        v=changed(slug,0,lambda d:d.append({k:"" for k in d[0]}));self.assertEqual(v["required"],3)
        v=changed(slug,1,lambda d:d.pop(3));self.assertEqual(v["slots"][4]["status"],"excluded_no_link_unobserved")
if __name__=="__main__":unittest.main()
