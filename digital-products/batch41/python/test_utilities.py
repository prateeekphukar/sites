"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'study-planned-vs-actual-anchor-review-drift-audit': ('study_planned_vs_actual_anchor_review_drift_audit', ['study-planned-vs-actual-anchor-review-drift-audit.authorities.csv', 'study-planned-vs-actual-anchor-review-drift-audit.records.csv']), 'study-deadline-backward-spacing-slack-audit': ('study_deadline_backward_spacing_slack_audit', ['study-deadline-backward-spacing-slack-audit.authorities.csv', 'study-deadline-backward-spacing-slack-audit.records.csv']), 'study-three-item-indivisible-capacity-mask-audit': ('study_three_item_indivisible_capacity_mask_audit', ['study-three-item-indivisible-capacity-mask-audit.authorities.csv', 'study-three-item-indivisible-capacity-mask-audit.records.csv']), 'study-two-day-fifo-review-backlog-cohort-audit': ('study_two_day_fifo_review_backlog_cohort_audit', ['study-two-day-fifo-review-backlog-cohort-audit.authorities.csv', 'study-two-day-fifo-review-backlog-cohort-audit.records.csv']), 'study-week-mask-eligible-day-offset-audit': ('study_week_mask_eligible_day_offset_audit', ['study-week-mask-eligible-day-offset-audit.authorities.csv', 'study-week-mask-eligible-day-offset-audit.records.csv']), 'study-six-position-topic-run-transition-audit': ('study_six_position_topic_run_transition_audit', ['study-six-position-topic-run-transition-audit.authorities.csv', 'study-six-position-topic-run-transition-audit.records.csv'])}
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
    def test_drift(self):
        s="study-planned-vs-actual-anchor-review-drift-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_actual_based="20",claimed_drift="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["drift"]),("held",2))
        r=changed(s,1,lambda d:d[1].update(day="12"))["scopes"][0]
        self.assertEqual((r["result"]["actual_based"],r["result"]["drift"]),(19,-1))
        r=changed(s,1,lambda d:d[1].update(day="13"))["scopes"][0]
        self.assertEqual(r["result"]["drift"],0)
        for mutation in [lambda d:d[1].update(day="9"),lambda d:d[1].update(day=""),lambda d:d[1].update(anchor="P"),lambda d:d[1].update(role="PLANNED"),lambda d:d[1].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(interval_two="0"))["scopes"][0]["result"])
    def test_slack(self):
        s="study-deadline-backward-spacing-slack-audit"
        r=changed(s,1,lambda d:d[0].update(starting_day="29",claimed_slack="-1",claimed_feasible="no"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["feasible"]),("held",False))
        r=changed(s,1,lambda d:d[0].update(starting_day="28",claimed_slack="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(deadline="1",starting_day="0",claimed_r1="-11",claimed_r2="-4",claimed_r3="-1",claimed_slack="-11",claimed_feasible="no"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["r1"]),("held",-11))
        for mutation in [lambda d:d[0].update(gap_one="0"),lambda d:d[0].update(buffer="366"),lambda d:d[0].update(starting_day="-1"),lambda d:d[0].update(claimed_slack=""),lambda d:d[0].update(unit="minute")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_mask(self):
        s="study-three-item-indivisible-capacity-mask-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_mask="1",claimed_priority="8",claimed_count="1",claimed_minutes="20"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["mask"]),("held",6))
        r=changed(s,0,lambda d:d[0].update(capacity="0",claimed_mask="0",claimed_priority="0",claimed_count="0",claimed_minutes="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[2].update(minutes="15"))["scopes"][0]
        self.assertEqual((r["result"]["mask"],r["result"]["priority"]),(1,8))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(position="1"),lambda d:d[1].update(item="A"),lambda d:d[1].update(minutes="0"),lambda d:d[1].update(priority="101"),lambda d:d[1].update(priority="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_fifo(self):
        s="study-two-day-fifo-review-backlog-cohort-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_old_rem="2",claimed_a2_rem="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["a2_rem"]),("held",2))
        r=changed(s,1,lambda d:(d[0].update(count="1"),d[1].update(count="1",capacity="5"),d[2].update(count="6",capacity="2")))["scopes"][0]
        self.assertEqual([r["result"][k] for k in ["old_rem","a1_rem","a2_rem","end_day1","end_day2","unused1","unused2"]],[0,0,4,0,4,3,0])
        r=changed(s,1,lambda d:(d[1].update(capacity="0"),d[2].update(capacity="0")))["scopes"][0]
        self.assertEqual((r["result"]["end_day1"],r["result"]["end_day2"]),(11,15))
        for mutation in [lambda d:d[0].update(capacity="0"),lambda d:d[2].update(alias="D1"),lambda d:d[2].update(role="DAY1"),lambda d:d[2].update(capacity=""),lambda d:d[2].update(count="-1"),lambda d:d[2].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_week(self):
        s="study-week-mask-eligible-day-offset-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_elapsed="4",claimed_due="8"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["elapsed"]),("held",5))
        r=changed(s,1,lambda d:d[0].update(eligible_number="5",claimed_r="5",claimed_elapsed="7",claimed_due="11"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(eligible_number="6",claimed_q="1",claimed_r="1",claimed_elapsed="10",claimed_due="14"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(**{"mask"+str(i):"1" for i in range(7)},claimed_m="7",claimed_elapsed="3",claimed_due="7"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(**{"mask"+str(i):"0" for i in range(7)}),lambda d:d[0].update(mask3="2"),lambda d:d[0].update(mask2=""),lambda d:d[0].update(eligible_number="0"),lambda d:d[0].update(start="-1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_run(self):
        s="study-six-position-topic-run-transition-audit"
        r=changed(s,0,lambda d:d[0].update(bound="1",claimed_within="no"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["within"]),("held",False))
        r=changed(s,1,lambda d:[x.update(topic=y) for x,y in zip(d,"AAABBB")])["scopes"][0]
        self.assertEqual((r["result"]["a"],r["result"]["b"],r["result"]["transitions"],r["result"]["longest"]),(3,3,1,3))
        r=changed(s,1,lambda d:[x.update(topic=y) for x,y in zip(d,"ABABAB")])["scopes"][0]
        self.assertEqual((r["result"]["transitions"],r["result"]["longest"]),(5,1))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(position="1"),lambda d:d[1].update(position="7"),lambda d:d[1].update(topic="C"),lambda d:d[1].update(topic=""),lambda d:d[1].update(evidence="receipt-R1")]:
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
