"""Actual stand-alone CLI subprocess regression cases; no real data."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'music-practice-tempo-condition-evidence': ('music_practice_tempo_condition_evidence', ['music-practice-tempo-condition-evidence.conditions.csv', 'music-practice-tempo-condition-evidence.attempts.csv']), 'music-recital-running-order-duration-audit': ('music_recital_running_order_duration_audit', ['music-recital-running-order-duration-audit.events.csv', 'music-recital-running-order-duration-audit.slots.csv', 'music-recital-running-order-duration-audit.observations.csv']), 'podcast-chapter-marker-version-audit': ('podcast_chapter_marker_version_audit', ['podcast-chapter-marker-version-audit.episodes.csv', 'podcast-chapter-marker-version-audit.required.csv', 'podcast-chapter-marker-version-audit.markers.csv']), 'podcast-platform-release-field-reconcile': ('podcast_platform_release_field_reconcile', ['podcast-platform-release-field-reconcile.required.csv', 'podcast-platform-release-field-reconcile.observations.csv']), 'tabletop-play-session-record-reconcile': ('tabletop_play_session_record_reconcile', ['tabletop-play-session-record-reconcile.sessions.csv', 'tabletop-play-session-record-reconcile.expected.csv', 'tabletop-play-session-record-reconcile.observations.csv', 'tabletop-play-session-record-reconcile.participants.csv']), 'tabletop-round-score-total-evidence': ('tabletop_round_score_total_evidence', ['tabletop-round-score-total-evidence.totals.csv', 'tabletop-round-score-total-evidence.required.csv', 'tabletop-round-score-total-evidence.points.csv'])}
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
    def test_practice(self):
        slug="music-practice-tempo-condition-evidence"
        for fn in [lambda d:d[0].update(revision="v9"),lambda d:d[0].update(beat_unit="UNIT-B"),lambda d:d[0].update(practice_minutes=""),lambda d:d[0].update(observed_bpm="0"),lambda d:d.append(d[0].copy())]:
            v=changed(slug,1,fn);self.assertEqual(v["counts"].get("target_met",0),0)
        v=changed(slug,1,lambda d:d[0].update(quality_score="0"));self.assertEqual(v["counts"].get("target_met",0),0);self.assertEqual(v["counts"]["target_not_met"],2)
    def test_running_order(self):
        slug="music-recital-running-order-duration-audit"
        for fn in [lambda d:d[0].update(position="2"),lambda d:d[0].update(observed_seconds=""),lambda d:d.append(d[0].copy()),lambda d:d[0].update(revision="v9"),lambda d:d.pop(0)]:
            v=changed(slug,2,fn);self.assertIsNone(v["events"][0]["recorded_seconds"])
        v=changed(slug,1,lambda d:d[0].update(slot_admin=""));self.assertEqual(v["events"][0]["required_slots"],2);self.assertIsNone(v["events"][0]["recorded_seconds"])
        v=changed(slug,2,lambda d:d[0].update(observed_seconds="0"));self.assertEqual(v["events"][0]["recorded_seconds"],45)
    def test_chapter(self):
        slug="podcast-chapter-marker-version-audit"
        v=changed(slug,2,lambda d:d[2].update(start_ms="3000"));self.assertEqual(v["episodes"][0]["status"],"aligned")
        for fn in [lambda d:d[0].update(start_ms=""),lambda d:d[0].update(revision="v9"),lambda d:d.append(d[0].copy()),lambda d:d[2].update(start_ms="10000")]:
            v=changed(slug,2,fn);self.assertEqual(v["episodes"][0]["status"],"hold_incomplete")
        v=changed(slug,1,lambda d:d[0].update(chapter_admin=""));self.assertEqual(v["episodes"][0]["required"],3);self.assertEqual(v["episodes"][0]["recorded_markers"],2)
        v=changed(slug,2,lambda d:d[0].update(start_ms="1"));self.assertEqual(v["episodes"][0]["status"],"hold_spacing_or_order")
    def test_release(self):
        slug="podcast-platform-release-field-reconcile"
        for fn in [lambda d:d[0].update(revision="v9"),lambda d:d[0].update(duration_ms=""),lambda d:d.append(d[0].copy()),lambda d:d[1].update(release_state="")]:
            v=changed(slug,1,fn);self.assertEqual(v["matched"],1);self.assertEqual(v["required"],3)
        v=changed(slug,0,lambda d:d[0].update(platform=""));self.assertEqual(v["required"],2);self.assertIsNone(v["coverage"])
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["required"],3);self.assertEqual(v["matched"],1)
    def test_session(self):
        slug="tabletop-play-session-record-reconcile"
        v=changed(slug,2,lambda d:d[0].update(duration_minutes=""));self.assertIsNone(v["sessions"][0]["recorded_minutes"]);self.assertEqual(v["sessions"][0]["recorded_present"],0)
        for fn in [lambda d:d[0].update(edition="ED9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(presence="unknown")]:
            v=changed(slug,3,fn);self.assertEqual(v["sessions"][0]["recorded_present"],0)
        v=changed(slug,1,lambda d:d[0].update(roster_admin=""));self.assertEqual(v["sessions"][0]["expected_participants"],3);self.assertEqual(v["sessions"][0]["recorded_present"],0)
    def test_score(self):
        slug="tabletop-round-score-total-evidence"
        for fn in [lambda d:d[2].update(points=""),lambda d:d[0].update(revision="v9"),lambda d:d.append(d[0].copy()),lambda d:d.append({**d[0],"round_key":"RX","observation_id":"OX","evidence":"ox"})]:
            v=changed(slug,2,fn);self.assertIsNone(v["participants"][0]["sum_points"])
        v=changed(slug,1,lambda d:d[0].update(round_admin=""));self.assertEqual(v["participants"][0]["required_rounds"],3);self.assertEqual(v["participants"][0]["recorded_rounds"],2)
        v=changed(slug,1,lambda d:d[0].update(round_key=""));self.assertEqual(v["participants"][0]["required_rounds"],2);self.assertIsNone(v["participants"][0]["coverage"])
        v=changed(slug,1,lambda d:d.append({k:"" for k in d[0]}));self.assertEqual(v["participants"][0]["required_rounds"],3)
        v=changed(slug,2,lambda d:d[0].update(points="0"));self.assertEqual(v["participants"][0]["difference"],-5);self.assertEqual(v["participants"][0]["status"],"variance")
if __name__=="__main__":unittest.main()
