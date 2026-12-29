"""Actual stand-alone CLI subprocess regression cases; no real data."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'decorative-print-spool-usage-balance-reconcile': ('decorative_print_spool_usage_balance_reconcile', ['decorative-print-spool-usage-balance-reconcile.spools.csv', 'decorative-print-spool-usage-balance-reconcile.events.csv']), 'decorative-print-batch-piece-outcome-reconcile': ('decorative_print_batch_piece_outcome_reconcile', ['decorative-print-batch-piece-outcome-reconcile.batches.csv', 'decorative-print-batch-piece-outcome-reconcile.required.csv', 'decorative-print-batch-piece-outcome-reconcile.observations.csv']), 'pottery-studio-piece-pickup-evidence': ('pottery_studio_piece_pickup_evidence', ['pottery-studio-piece-pickup-evidence.required.csv', 'pottery-studio-piece-pickup-evidence.observations.csv']), 'pottery-test-tile-record-identity-reconcile': ('pottery_test_tile_record_identity_reconcile', ['pottery-test-tile-record-identity-reconcile.required.csv', 'pottery-test-tile-record-identity-reconcile.observations.csv']), 'backup-snapshot-window-evidence-audit': ('backup_snapshot_window_evidence_audit', ['backup-snapshot-window-evidence-audit.required.csv', 'backup-snapshot-window-evidence-audit.observations.csv']), 'backup-restore-sample-verification-coverage': ('backup_restore_sample_verification_coverage', ['backup-restore-sample-verification-coverage.required.csv', 'backup-restore-sample-verification-coverage.observations.csv'])}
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
    def test_spool(self):
        slug="decorative-print-spool-usage-balance-reconcile"
        for fn in [lambda d:d[0].update(used_grams=""),lambda d:d[0].update(used_grams="-1"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(revision="v9"),lambda d:d[0].update(occurred_at="2027-01-01T11:00:00+00:00"),lambda d:d[0].update(decorative_job="UNKNOWN")]:
            v=changed(slug,1,fn);self.assertIsNone(v["spools"][0]["calculated_remaining_grams"])
        v=changed(slug,1,lambda d:d[0].update(used_grams="0"));self.assertEqual(v["spools"][0]["difference_grams"],"10.000000")
        v=changed(slug,0,lambda d:d[1].update(zero_usage_events_affirmed="no"));self.assertIsNone(v["spools"][1]["recorded_used_grams"])
    def test_batch(self):
        slug="decorative-print-batch-piece-outcome-reconcile"
        for fn in [lambda d:d[0].update(outcome="unknown"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(revision="v9"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,2,fn);self.assertIsNone(v["batches"][0]["calculated_totals"]);self.assertEqual(v["batches"][0]["required"],3)
        v=changed(slug,1,lambda d:d[0].update(piece_admin=""));self.assertEqual(v["batches"][0]["required"],3);self.assertEqual(v["batches"][0]["recorded"],2)
        v=changed(slug,0,lambda d:d[0].update(declared_attempted="3"));self.assertIsNone(v["batches"][0]["calculated_totals"])
        v=changed(slug,0,lambda d:d[0].update(decorative_kind="other"));self.assertIsNone(v["batches"][0]["calculated_totals"])
        v=changed(slug,2,lambda d:d[0].update(outcome="not_produced"));self.assertEqual(v["batches"][0]["differences"]["attempted"],-1)
    def test_pickup(self):
        slug="pottery-studio-piece-pickup-evidence"
        for fn in [lambda d:d[0].update(owner_alias="OTHER"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(batch_revision="v9"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,1,fn);self.assertEqual(v["collected"],0);self.assertEqual(v["required"],5)
        v=changed(slug,0,lambda d:d[0].update(piece_admin=""));self.assertEqual(v["required"],5);self.assertEqual(v["collected"],0)
        v=changed(slug,0,lambda d:d[0].update(piece=""));self.assertEqual(v["required"],4);self.assertIsNone(v["collection_coverage"])
    def test_tile(self):
        slug="pottery-test-tile-record-identity-reconcile"
        for fn in [lambda d:d[0].update(tile_tag="TAG2"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(record_revision="v9"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00"),lambda d:d[0].update(outcome="not_recorded")]:
            v=changed(slug,1,fn);self.assertEqual(v["matched"],0);self.assertEqual(v["required"],4)
        v=changed(slug,1,lambda d:d[0].update(outcome="not_recorded",appearance_label=""));self.assertEqual(v["matched"],0);self.assertEqual(v["tiles"][0]["status"],"recorded_no_result")
    def test_windows(self):
        slug="backup-snapshot-window-evidence-audit"
        for fn in [lambda d:d[0].update(completed_at="2027-01-01T09:00:00+00:00"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(policy_revision="v9"),lambda d:d[0].update(snapshot_alias="SNAP-B")]:
            v=changed(slug,1,fn);self.assertEqual(v["succeeded"],0)
        v=changed(slug,0,lambda d:d[1].update(window_start="2027-01-01T08:59:59+00:00"));self.assertEqual(v["windows"][0]["status"],"hold_overlapping_window");self.assertEqual(v["windows"][1]["status"],"hold_overlapping_window")
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["required"],4);self.assertEqual(v["succeeded"],0)
        v=changed(slug,0,lambda d:d.append({**d[0],"window_end":"2027-01-01T09:30:00+00:00","baseline_admin":"A99","evidence":"a99"}));self.assertEqual(v["windows"][1]["status"],"hold_overlapping_window");self.assertEqual(v["required"],4)
        v=changed(slug,1,lambda d:d[2].update(observed_at="2027-01-01T10:59:59+00:00"));self.assertEqual(v["recorded"],2)
    def test_restore(self):
        slug="backup-restore-sample-verification-coverage"
        for fn in [lambda d:d[0].update(observed_bytes=""),lambda d:d[0].update(fingerprint_label="FP-X"),lambda d:d[0].update(revision="v9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,1,fn);self.assertEqual(v["matched"],0);self.assertEqual(v["required"],4)
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["required"],4);self.assertEqual(v["matched"],0)
        v=changed(slug,0,lambda d:d[0].update(sample_key=""));self.assertEqual(v["required"],3);self.assertIsNone(v["coverage"])
        v=changed(slug,0,lambda d:d.append({k:"" for k in d[0]}));self.assertEqual(v["required"],4)
if __name__=="__main__":unittest.main()
