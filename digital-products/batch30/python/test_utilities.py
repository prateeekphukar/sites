"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'puzzle-crossword-shared-start-number-audit': ('puzzle_crossword_shared_start_number_audit', ['puzzle-crossword-shared-start-number-audit.authorities.csv', 'puzzle-crossword-shared-start-number-audit.records.csv']), 'puzzle-crossword-intersection-letter-audit': ('puzzle_crossword_intersection_letter_audit', ['puzzle-crossword-intersection-letter-audit.authorities.csv', 'puzzle-crossword-intersection-letter-audit.records.csv']), 'puzzle-wordsearch-exact-occurrence-audit': ('puzzle_wordsearch_exact_occurrence_audit', ['puzzle-wordsearch-exact-occurrence-audit.authorities.csv', 'puzzle-wordsearch-exact-occurrence-audit.records.csv']), 'puzzle-scramble-letter-multiplicity-audit': ('puzzle_scramble_letter_multiplicity_audit', ['puzzle-scramble-letter-multiplicity-audit.authorities.csv', 'puzzle-scramble-letter-multiplicity-audit.records.csv']), 'puzzle-bingo-pair-overlap-budget': ('puzzle_bingo_pair_overlap_budget', ['puzzle-bingo-pair-overlap-budget.authorities.csv', 'puzzle-bingo-pair-overlap-budget.records.csv']), 'puzzle-mini-sudoku-key-consistency-audit': ('puzzle_mini_sudoku_key_consistency_audit', ['puzzle-mini-sudoku-key-consistency-audit.authorities.csv', 'puzzle-mini-sudoku-key-consistency-audit.records.csv'])}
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
    def test_number(self):
        s="puzzle-crossword-shared-start-number-audit"
        r=changed(s,1,lambda d:(d[1].update(claimed_number="2"),d[2].update(claimed_number="3")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["distinct_starts"]),("held",2))
        r=changed(s,1,lambda d:(d[1].update(column="2",claimed_number="2"),d[2].update(claimed_number="3")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["distinct_starts"]),("aligned",3))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(direction="A"),lambda d:d[1].update(row="0"),lambda d:d[1].update(column="11"),lambda d:d[1].update(direction="a"),lambda d:d[1].update(claimed_number=""),lambda d:d[1].update(version="v2")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_intersection(self):
        s="puzzle-crossword-intersection-letter-audit"
        r=changed(s,1,lambda d:d[1].update(letters="BAT"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["intersection"]["down_letter"]),("aligned","A"))
        r=changed(s,1,lambda d:d[1].update(column="4"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["crosses"]),("held",False))
        r=changed(s,1,lambda d:d[1].update(row="2",letters="AT"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["intersection"]["down_offset"]),("aligned",0))
        for mutation in [lambda d:d[1].update(row="9"),lambda d:d[1].update(letters="bat"),lambda d:d[1].update(direction="A"),lambda d:d[1].update(letters="A"),lambda d:d[1].update(letters="ABCDEFGHI")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_search(self):
        s="puzzle-wordsearch-exact-occurrence-audit"
        r=changed(s,1,lambda d:d[2].update(letters="XXXX"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["occurrences"],r["result"]["paths_checked"]),("aligned",1,48))
        r=changed(s,1,lambda d:(d[0].update(letters="XXXX"),d[2].update(letters="XXXX")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["occurrences"]),("held",0))
        r=changed(s,1,lambda d:d[0].update(letters="XXXX"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["claim_matches"]),("held",False))
        r=changed(s,1,lambda d:(d[0].update(letters="XTAC"),d[2].update(letters="XXXX")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["matches"]),("held",[{"row":1,"column":4,"direction":"W"}]))
        for mutation in [lambda d:d[0].update(target="CAC"),lambda d:d[0].update(claimed_direction="UP"),lambda d:d[0].update(claimed_row="0")]:
            self.assertIsNone(changed(s,0,mutation)["scopes"][0]["result"])
        for mutation in [lambda d:d[1].update(letters="XXX"),lambda d:d[1].update(row="1"),lambda d:d[1].update(letters="xxxx")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_scramble(self):
        s="puzzle-scramble-letter-multiplicity-audit"
        r=changed(s,1,lambda d:d[0].update(candidate="BACA"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["delta"]),("aligned",{}))
        r=changed(s,1,lambda d:d[0].update(candidate="AABC"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["different_order"]),("held",False))
        r=changed(s,1,lambda d:d[0].update(candidate="ABC"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["delta"]),("held",{"A":-1}))
        for mutation in [lambda d:d[0].update(candidate="baca"),lambda d:d[0].update(source="AA"),lambda d:d[0].update(candidate="AB1C"),lambda d:d[0].update(source="AAAAAAAAA")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_bingo(self):
        s="puzzle-bingo-pair-overlap-budget"
        r=changed(s,0,lambda d:d[0].update(cap="6"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["excess"]),("aligned",0))
        r=changed(s,1,lambda d:d[1].update(token7="G",token8="H"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["overlap_count"]),("held",8))
        r=changed(s,1,lambda d:d[1].update(**{"token"+str(i+1):x for i,x in enumerate("IJKLMNOP")}))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["overlap_count"]),("aligned",0))
        for mutation in [lambda d:d[1].update(token8="FREE"),lambda d:d[1].update(token8="I"),lambda d:d[1].update(token8="j"),lambda d:d[1].update(token8="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(cap="9"))["scopes"][0]["result"])
    def test_sudoku(self):
        s="puzzle-mini-sudoku-key-consistency-audit"
        def fix(d):
            for i,x in enumerate(["1234","3412","2143","4321"]):d[i]["solution"]=x
        r=changed(s,1,fix)["scopes"][0]
        self.assertEqual((r["status"],r["result"]["bad_boxes"]),("aligned",[]))
        def conflict(d):
            fix(d);d[1]["clue"]="1000"
        r=changed(s,1,conflict)["scopes"][0]
        self.assertEqual((r["status"],r["result"]["clue_conflicts"]),("held",[{"row":2,"column":1}]))
        def duplicate(d):
            fix(d);d[0]["solution"]="1134"
        r=changed(s,1,duplicate)["scopes"][0]
        self.assertEqual((r["status"],r["result"]["bad_rows"],r["result"]["bad_columns"]),("held",[1],[2]))
        for mutation in [lambda d:d[0].update(solution="0234"),lambda d:d[0].update(clue="5000"),lambda d:d[1].update(row="1"),lambda d:d[0].update(solution="123")]:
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
