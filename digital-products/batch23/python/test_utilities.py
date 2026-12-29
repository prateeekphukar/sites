"""Actual stand-alone CLI subprocess regression cases; no real data."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'video-ingest-media-card-clip-coverage': ('video_ingest_media_card_clip_coverage', ['video-ingest-media-card-clip-coverage.required.csv', 'video-ingest-media-card-clip-coverage.observations.csv']), 'video-edit-source-range-duration-reconcile': ('video_edit_source_range_duration_reconcile', ['video-edit-source-range-duration-reconcile.sources.csv', 'video-edit-source-range-duration-reconcile.ranges.csv', 'video-edit-source-range-duration-reconcile.reports.csv']), 'collectible-card-binder-pocket-occupancy-audit': ('collectible_card_binder_pocket_occupancy_audit', ['collectible-card-binder-pocket-occupancy-audit.binders.csv', 'collectible-card-binder-pocket-occupancy-audit.required.csv', 'collectible-card-binder-pocket-occupancy-audit.observations.csv']), 'collectible-card-set-variant-copy-coverage': ('collectible_card_set_variant_copy_coverage', ['collectible-card-set-variant-copy-coverage.sets.csv', 'collectible-card-set-variant-copy-coverage.required.csv', 'collectible-card-set-variant-copy-coverage.copies.csv']), 'assessment-rubric-criterion-record-coverage': ('assessment_rubric_criterion_record_coverage', ['assessment-rubric-criterion-record-coverage.required.csv', 'assessment-rubric-criterion-record-coverage.observations.csv']), 'gradebook-category-weight-allocation-audit': ('gradebook_category_weight_allocation_audit', ['gradebook-category-weight-allocation-audit.required.csv', 'gradebook-category-weight-allocation-audit.observations.csv'])}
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
    def test_ingest(self):
        slug="video-ingest-media-card-clip-coverage"
        for fn in [lambda d:d[0].update(revision="v9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00"),lambda d:d[0].update(ingest_state="unknown")]:
            v=changed(slug,1,fn);self.assertEqual(v["copied"],0);self.assertEqual(v["required"],4)
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["required"],4);self.assertEqual(v["copied"],0)
        v=changed(slug,0,lambda d:d[0].update(clip=""));self.assertEqual(v["required"],3);self.assertIsNone(v["copy_coverage"])
        v=changed(slug,0,lambda d:d.append({k:"" for k in d[0]}));self.assertEqual(v["required"],4)
    def test_range(self):
        slug="video-edit-source-range-duration-reconcile"
        for fn in [lambda d:d[0].update(in_ms="-1"),lambda d:d[0].update(out_ms="10001"),lambda d:d[0].update(out_ms="0"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(revision="v9")]:
            v=changed(slug,1,fn);self.assertEqual(v["sources"][0]["compared"],1)
        v=changed(slug,1,lambda d:d[0].update(range_admin=""));self.assertEqual(v["sources"][0]["required_segments"],3);self.assertEqual(v["sources"][0]["compared"],1)
        v=changed(slug,2,lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00"));self.assertEqual(v["sources"][0]["compared"],1)
        v=changed(slug,2,lambda d:d[0].update(reported_duration_ms="0"));self.assertEqual(v["sources"][0]["segments"][0]["difference_ms"],-3000)
    def test_binder(self):
        slug="collectible-card-binder-pocket-occupancy-audit"
        for fn in [lambda d:d[0].update(revision="v9"),lambda d:d.append({**d[0],"page":"01","observation_id":"O9","evidence":"o9"}),lambda d:d[1].update(state="occupied",copy_alias="COPY1"),lambda d:d[0].update(pocket="4"),lambda d:d[0].update(state="empty")]:
            v=changed(slug,2,fn);self.assertEqual(v["binders"][0]["matched"],0)
        v=changed(slug,1,lambda d:d[0].update(pocket_admin=""));self.assertEqual(v["binders"][0]["required"],3);self.assertEqual(v["binders"][0]["matched"],0)
        v=changed(slug,1,lambda d:d[1].update(copy_alias="COPY1"));self.assertEqual(v["binders"][0]["matched"],0)
    def test_set(self):
        slug="collectible-card-set-variant-copy-coverage"
        for fn in [lambda d:d[0].update(copy_id="COPY3"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(revision="v9"),lambda d:d[0].update(ownership="unknown"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,2,fn);self.assertIsNone(v["sets"][0]["variants"][0]["owned_count"])
        v=changed(slug,1,lambda d:d[0].update(variant_admin=""));self.assertEqual(v["sets"][0]["required_pairs"],3);self.assertIsNone(v["sets"][0]["variants"][0]["owned_count"])
        v=changed(slug,1,lambda d:d[1].update(zero_owned_affirmed="no"));self.assertIsNone(v["sets"][0]["variants"][1]["owned_count"])
        v=changed(slug,1,lambda d:d[0].update(zero_owned_affirmed="yes"));self.assertIsNone(v["sets"][0]["variants"][0]["owned_count"])
    def test_rubric(self):
        slug="assessment-rubric-criterion-record-coverage"
        for fn in [lambda d:d[0].update(score=""),lambda d:d[0].update(score="5"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(rubric_revision="v9"),lambda d:d[0].update(state="exempt",score="")]:
            v=changed(slug,1,fn);self.assertIsNone(v["exercises"][0]["recorded_points_sum"])
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["exercises"][0]["required_criteria"],2);self.assertEqual(v["exercises"][0]["recorded_scores"],1)
        v=changed(slug,1,lambda d:d[0].update(state="not_scored",score=""));self.assertIsNone(v["exercises"][0]["recorded_points_sum"])
    def test_weights(self):
        slug="gradebook-category-weight-allocation-audit"
        for fn in [lambda d:d[0].update(observed_percent=""),lambda d:d[0].update(observed_percent="100.01"),lambda d:d[0].update(observed_percent="60.001"),lambda d:d[0].update(observed_percent="59.99"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(revision="v9")]:
            v=changed(slug,1,fn);self.assertIsNone(v["configurations"][0]["required_total_bp"])
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["configurations"][0]["required_categories"],3);self.assertEqual(v["configurations"][0]["matched"],2)
        v=changed(slug,0,lambda d:d[0].update(category=""));self.assertEqual(v["configurations"][0]["required_categories"],2);self.assertIsNone(v["configurations"][0]["coverage"])
if __name__=="__main__":unittest.main()
