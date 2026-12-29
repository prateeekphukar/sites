"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'club-two-leg-swapped-side-aggregate-audit': ('club_two_leg_swapped_side_aggregate_audit', ['club-two-leg-swapped-side-aggregate-audit.authorities.csv', 'club-two-leg-swapped-side-aggregate-audit.records.csv']), 'club-tied-trio-mini-table-audit': ('club_tied_trio_mini_table_audit', ['club-tied-trio-mini-table-audit.authorities.csv', 'club-tied-trio-mini-table-audit.records.csv']), 'club-shared-competition-rank-reconcile': ('club_shared_competition_rank_reconcile', ['club-shared-competition-rank-reconcile.authorities.csv', 'club-shared-competition-rank-reconcile.records.csv']), 'club-semifinal-final-participant-provenance': ('club_semifinal_final_participant_provenance', ['club-semifinal-final-participant-provenance.authorities.csv', 'club-semifinal-final-participant-provenance.records.csv']), 'club-three-team-bye-round-partition-audit': ('club_three_team_bye_round_partition_audit', ['club-three-team-bye-round-partition-audit.authorities.csv', 'club-three-team-bye-round-partition-audit.records.csv']), 'club-four-player-rotating-partner-audit': ('club_four_player_rotating_partner_audit', ['club-four-player-rotating-partner-audit.authorities.csv', 'club-four-player-rotating-partner-audit.records.csv'])}
def invoke(slug,paths=None,cutoff=NOW):
    stem,files=SPECS[slug]
    return subprocess.run([sys.executable,str(ROOT/(stem+".py")),*map(str,paths or [ROOT/"samples"/f for f in files]),"--as-of",cutoff],capture_output=True,text=True)
def changed(slug,index,fn):
    _,files=SPECS[slug]
    with tempfile.TemporaryDirectory() as td:
        paths=[ROOT/"samples"/f for f in files];src=paths[index]
        with src.open(newline="") as f:
            reader=csv.DictReader(f);headers=reader.fieldnames;data=list(reader)
        fn(data);dest=Path(td)/src.name
        with dest.open("w",newline="") as f:
            w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(data)
        paths[index]=dest;r=invoke(slug,paths)
        assert r.returncode==0,r.stderr
        return json.loads(r.stdout)
class TestUtilities(unittest.TestCase):
    def test_all_exact_cli(self):
        for slug in SPECS:
            with self.subTest(slug=slug):
                r=invoke(slug);self.assertEqual(r.returncode,0,r.stderr)
                self.assertEqual(json.loads(r.stdout),json.loads((ROOT/"samples"/(slug+".expected.json")).read_text()))
    def test_cutoff_and_schema(self):
        for slug in SPECS:
            with self.subTest(slug=slug):
                self.assertEqual(invoke(slug,cutoff="2027-01-01T12:00:00").returncode,2)
                with tempfile.TemporaryDirectory() as td:
                    bad=Path(td)/"bad.csv";bad.write_text("wrong,wrong\n1,2\n")
                    paths=[ROOT/"samples"/f for f in SPECS[slug][1]];paths[0]=bad
                    self.assertEqual(invoke(slug,paths).returncode,2)
    def test_two_leg(self):
        s="club-two-leg-swapped-side-aggregate-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_a="1",claimed_b="5"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["identity_totals"],r["result"]["higher_alias"]),("held",{"A":4,"B":2},None))
        r=changed(s,1,lambda d:(d[0].update(home_score="1",away_score="0"),d[1].update(home_score="1",away_score="0")))["scopes"][0]
        self.assertEqual((r["result"]["tie"],r["result"]["identity_totals"],r["result"]["higher_alias"]),(True,{"A":1,"B":1},None))
        with tempfile.TemporaryDirectory() as td:
            paths=[]
            for index,name in enumerate(SPECS[s][1]):
                with (ROOT/"samples"/name).open(newline="") as f:
                    rd=csv.DictReader(f);data=list(rd);fields=rd.fieldnames
                if index==0:data[0].update(claimed_a="1",claimed_b="1")
                else:
                    for row in data:row.update(home_score="1",away_score="0")
                path=Path(td)/name
                with path.open("w",newline="") as f:
                    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(data)
                paths.append(path)
            rr=invoke(s,paths);self.assertEqual(rr.returncode,0,rr.stderr)
            r=json.loads(rr.stdout)["scopes"][0]
            self.assertEqual((r["status"],r["result"]["tie"],r["result"]["higher_alias"]),("aligned",True,None))
        for mutation in [lambda d:d[1].update(home="A",away="B"),lambda d:d[1].update(state="PENDING"),lambda d:d[1].update(home_score=""),lambda d:d[1].update(away_score="10001"),lambda d:d[1].update(leg="1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(team_b="A"))["scopes"][0]["result"])
    def test_mini(self):
        s="club-tied-trio-mini-table-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_diff_a="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["mini_table"]["A"]["difference"]),("held",2))
        r=changed(s,1,lambda d:d[0].update(home_score="0"))["scopes"][0]
        self.assertEqual((r["result"]["mini_table"]["A"]["points"],r["result"]["mini_table"]["B"]["points"]),(1,4))
        r=changed(s,1,lambda d:d[0].update(home="B",away="A",home_score="0",away_score="3"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(home="B",away="A"),lambda d:d[1].update(away="Z"),lambda d:d[1].update(state="PENDING"),lambda d:d[1].update(home_score="-1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        for mutation in [lambda d:d[0].update(overall_b="7"),lambda d:d[0].update(claimed_diff_b=""),lambda d:d[0].update(team_c="A")]:
            self.assertIsNone(changed(s,0,mutation)["scopes"][0]["result"])
    def test_rank(self):
        s="club-shared-competition-rank-reconcile"
        r=changed(s,1,lambda d:d[1].update(claimed_rank="2"))["scopes"][0]
        self.assertEqual((r["status"],[x["expected_rank"] for x in r["result"]["ranks"]]),("held",[1,1,3,4]))
        r=changed(s,1,lambda d:d[2].update(score_for="11",score_against="6"))["scopes"][0]
        self.assertEqual([x["expected_rank"] for x in r["result"]["ranks"]],[2,2,1,4])
        r=changed(s,1,lambda d:[x.update(points="0",score_for="0",score_against="0",claimed_rank="1") for x in d])["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(team="A"),lambda d:d[1].update(points=""),lambda d:d[1].update(score_against="-1"),lambda d:d[1].update(claimed_rank="0")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_semi(self):
        s="club-semifinal-final-participant-provenance"
        r=changed(s,0,lambda d:d[0].update(final_slot_two="C"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["winning_aliases"]),("held",["A","D"]))
        r=changed(s,1,lambda d:d[0].update(home_score="1"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["winning_aliases"]),("held",[None,"D"]))
        r=changed(s,1,lambda d:d[0].update(home="B",away="A",home_score="1",away_score="2"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        self.assertEqual(changed(s,0,lambda d:d[0].update(final_slot_one="D",final_slot_two="A"))["scopes"][0]["status"],"held")
        for mutation in [lambda d:d[1].update(away="A"),lambda d:d[1].update(state="PENDING"),lambda d:d[1].update(semi="1"),lambda d:d[1].update(home_score="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_bye(self):
        s="club-three-team-bye-round-partition-audit"
        r=changed(s,1,lambda d:d[0].update(bye="B"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["partition_failures"],[x["count"] for x in r["result"]["pair_counts"]]),("held",[1],[1,1,1]))
        r=changed(s,1,lambda d:d[2].update(played_one="A",played_two="B",bye="C"))["scopes"][0]
        self.assertEqual((r["status"],[x["count"] for x in r["result"]["pair_counts"]]),("held",[2,1,0]))
        r=changed(s,1,lambda d:d[0].update(played_one="B",played_two="A"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(round="2"),lambda d:d[0].update(bye=""),lambda d:d[0].update(played_two="A"),lambda d:d[0].update(bye="Z")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_partner(self):
        s="club-four-player-rotating-partner-audit"
        r=changed(s,1,lambda d:d[2].update(side_one_a="A",side_one_b="B",side_two_a="C",side_two_b="D"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["missing_partner_pairs"],r["result"]["repeated_partner_pairs"],r["result"]["opponent_count_mismatches"]),("held",2,2,4))
        r=changed(s,1,lambda d:d[0].update(side_one_a="D",side_one_b="C",side_two_a="B",side_two_b="A"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(round="2"),lambda d:d[0].update(side_two_b="A"),lambda d:d[0].update(side_two_b="Z"),lambda d:d[0].update(side_one_a="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_inventory(self):
        for s in SPECS:
            for mutation in [lambda d:d[0].update(admin=""),lambda d:d[0].update(complete="no"),lambda d:d[0].update(expected="0")]:
                self.assertEqual(changed(s,0,mutation)["scopes"][0]["status"],"held")
            r=changed(s,1,lambda d:d[0].update(scope=""))
            self.assertFalse(r["summary"]["all_aligned"])
            self.assertTrue(any(x["scope"]=="" and x["status"]=="held" for x in r["scopes"]))
            self.assertEqual(changed(s,1,lambda d:d.append({k:"" for k in d[0]})),json.loads((ROOT/"samples"/(s+".expected.json")).read_text()))
if __name__=="__main__":unittest.main()
