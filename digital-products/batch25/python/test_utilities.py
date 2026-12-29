"""Actual stand-alone CLI subprocess regression cases; no real data."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'manuscript-chapter-revision-word-count-reconcile': ('manuscript_chapter_revision_word_count_reconcile', ['manuscript-chapter-revision-word-count-reconcile.projects.csv', 'manuscript-chapter-revision-word-count-reconcile.required.csv', 'manuscript-chapter-revision-word-count-reconcile.observations.csv']), 'manuscript-cross-reference-target-coverage-audit': ('manuscript_cross_reference_target_coverage_audit', ['manuscript-cross-reference-target-coverage-audit.targets.csv', 'manuscript-cross-reference-target-coverage-audit.required.csv', 'manuscript-cross-reference-target-coverage-audit.observations.csv']), 'conference-abstract-version-decision-evidence-reconcile': ('conference_abstract_version_decision_evidence_reconcile', ['conference-abstract-version-decision-evidence-reconcile.required.csv', 'conference-abstract-version-decision-evidence-reconcile.observations.csv']), 'conference-poster-board-session-assignment-audit': ('conference_poster_board_session_assignment_audit', ['conference-poster-board-session-assignment-audit.required.csv', 'conference-poster-board-session-assignment-audit.observations.csv']), 'coffee-blind-sample-code-reveal-reconcile': ('coffee_blind_sample_code_reveal_reconcile', ['coffee-blind-sample-code-reveal-reconcile.required.csv', 'coffee-blind-sample-code-reveal-reconcile.observations.csv']), 'coffee-replicate-score-record-coverage-audit': ('coffee_replicate_score_record_coverage_audit', ['coffee-replicate-score-record-coverage-audit.sessions.csv', 'coffee-replicate-score-record-coverage-audit.required.csv', 'coffee-replicate-score-record-coverage-audit.observations.csv'])}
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
    def test_chapters(self):
        slug="manuscript-chapter-revision-word-count-reconcile"
        for fn in [lambda d:d[0].update(actual_words=""),lambda d:d[0].update(actual_words="-1"),lambda d:d[0].update(sequence="2"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(revision="v9"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,2,fn);self.assertIsNone(v["projects"][0]["actual_total"])
        v=changed(slug,0,lambda d:d[0].update(expected_chapters="3"));self.assertIsNone(v["projects"][0]["difference_total"])
        v=changed(slug,1,lambda d:d[0].update(chapter_admin=""));self.assertEqual(v["projects"][0]["known_keys"],2);self.assertEqual(v["projects"][0]["compared"],1)
        v=changed(slug,2,lambda d:d[0].update(actual_words="0"));self.assertEqual(v["projects"][0]["difference_total"],-100)
    def test_cross_refs(self):
        slug="manuscript-cross-reference-target-coverage-audit"
        v=changed(slug,0,lambda d:d.append({**d[0],"target_admin":"A9","evidence":"a9"}));self.assertEqual(v["matched"],0);self.assertEqual(v["held_targets"],[["PR1","T1"]])
        for fn in [lambda d:d[0].update(resolved_target_id="T2",resolved_target_type="table",resolved_target_revision="tv2"),lambda d:d[0].update(resolved_target_revision="tv9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(revision="v9"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,2,fn);self.assertEqual(v["matched"],1)
        v=changed(slug,1,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["required"],4);self.assertEqual(v["matched"],1)
        v=changed(slug,1,lambda d:d[0].update(occurrence=""));self.assertEqual(v["required"],3);self.assertIsNone(v["coverage"])
    def test_decision(self):
        slug="conference-abstract-version-decision-evidence-reconcile"
        for fn in [lambda d:d[0].update(receipt_alias=""),lambda d:d[0].update(observed_revision="v9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(receipt_alias="REC3"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,1,fn);self.assertLess(v["final_receipts"],2)
        v=changed(slug,1,lambda d:d[1].update(receipt_alias="REC-P"));self.assertEqual(v["recorded"],2)
        v=changed(slug,0,lambda d:d[0].update(abstract_admin=""));self.assertEqual(v["required"],5);self.assertEqual(v["recorded"],2)
        v=changed(slug,0,lambda d:d.append({k:"" for k in d[0]}));self.assertEqual(v["required"],5)
    def test_boards(self):
        slug="conference-poster-board-session-assignment-audit"
        for fn in [lambda d:d[0].update(layout_revision="v9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00"),lambda d:d[0].update(poster_alias="POST9")]:
            v=changed(slug,1,fn);self.assertEqual(v["matched_confirmed"],1)
        v=changed(slug,1,lambda d:d[1].update(poster_alias="POST1",state="confirmed"));self.assertEqual(v["matched_confirmed"],1);self.assertEqual(v["boards"][0]["status"],"hold_competing_observed_poster")
        v=changed(slug,0,lambda d:d[1].update(poster_alias="POST1"));self.assertEqual(v["matched_confirmed"],1)
        v=changed(slug,0,lambda d:d[0].update(capacity="2"));self.assertEqual(v["matched_confirmed"],1)
        v=changed(slug,0,lambda d:d[0].update(board_admin=""));self.assertEqual(v["required"],4);self.assertEqual(v["matched_confirmed"],1)
    def test_reveal(self):
        slug="coffee-blind-sample-code-reveal-reconcile"
        for fn in [lambda d:d[0].update(key_version="v9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00"),lambda d:d[0].update(reveal_state="unrevealed")]:
            v=changed(slug,1,fn);self.assertEqual(v["matched"],1)
        v=changed(slug,1,lambda d:d[2].update(revealed_alias="SAMPLE-A"));self.assertEqual(v["matched"],1);self.assertEqual(v["codes"][0]["status"],"hold_competing_revealed_alias")
        v=changed(slug,0,lambda d:d[1].update(sample_alias="SAMPLE-A"));self.assertEqual(v["matched"],1)
        v=changed(slug,0,lambda d:d[0].update(code_admin=""));self.assertEqual(v["required"],5);self.assertEqual(v["matched"],1)
        v=changed(slug,1,lambda d:d[1].update(reveal_state="revealed",revealed_alias="SAMPLE-B"));self.assertEqual(v["matched"],3)
    def test_replicates(self):
        slug="coffee-replicate-score-record-coverage-audit"
        for fn in [lambda d:d[0].update(score=""),lambda d:d[0].update(score="-1"),lambda d:d[0].update(score="11"),lambda d:d[0].update(score="1.5"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(reviewer_alias="REV-X"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,2,fn);self.assertIsNone(v["samples"][0]["mean_recorded_score"])
        v=changed(slug,0,lambda d:d[0].update(expected_replicates="3"));self.assertIsNone(v["samples"][0]["mean_recorded_score"])
        v=changed(slug,1,lambda d:d[0].update(replicate_admin=""));self.assertEqual(v["samples"][0]["known_keys"],2);self.assertEqual(v["samples"][0]["recorded_valid"],1)
        v=changed(slug,2,lambda d:d[1].update(score="0"));self.assertEqual(v["samples"][0]["mean_recorded_score"],"0.000000")
if __name__=="__main__":unittest.main()
