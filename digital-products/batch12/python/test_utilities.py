"""Actual command entrypoint fixtures and deliberate synthetic CSV failures."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent; S=ROOT/'samples'; CUTOFF='2027-01-01T12:00Z'
CASE={
 'recipe_yield_proportion_scale':['recipe-yields.csv','recipe-ingredients.csv'],
 'kitchen_batch_observed_yield_variance':['batch-plans.csv','batch-outcomes.csv'],
 'language_scenario_intent_evidence':['scenario-attempts.csv','scenario-requirements.csv','scenario-evaluations.csv'],
 'language_correction_recurrence_check':['correction-baselines.csv','correction-observations.csv'],
 'knitting_swatch_gauge_comparison':['gauge-targets.csv','gauge-observations.csv'],
 'knitting_section_row_progress_reconcile':['row-sections.csv','row-records.csv'],
}
def cli(name,paths=None,cutoff=CUTOFF):
    return subprocess.run([sys.executable,'-B',str(ROOT/(name+'.py')),*map(str,paths or [S/p for p in CASE[name]]),'--as-of',cutoff],capture_output=True,text=True)
class EvidenceReviewTests(unittest.TestCase):
    def result(self,name,paths=None):
        r=cli(name,paths);self.assertEqual(r.returncode,0,r.stderr);return json.loads(r.stdout)
    def mutate(self,name,index,func):
        paths=[S/f for f in CASE[name]]
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'mutated.csv'
            with paths[index].open(newline='') as f:data=list(csv.reader(f))
            func(data)
            with p.open('w',newline='') as f:csv.writer(f).writerows(data)
            paths[index]=p
            return self.result(name,paths)
    def test_fixtures(self):
        for name in CASE:
            with self.subTest(name=name):self.assertEqual(self.result(name),json.loads((S/(name+'.expected.json')).read_text()))
    def test_naive_cutoff_fails(self):
        for name in CASE:
            with self.subTest(name=name):self.assertEqual(cli(name,cutoff='2027-01-01T12:00').returncode,2)
    def test_bad_headers_fail(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'bad.csv';p.write_text('bad,bad\n1,2\n')
            for name in CASE:
                with self.subTest(name=name):self.assertEqual(cli(name,[p,*[S/f for f in CASE[name][1:]]]).returncode,2)
    def test_recipe_duplicate_ingredient_and_unknown_quantity(self):
        n='recipe_yield_proportion_scale'
        d=self.mutate(n,1,lambda x:x.append(x[1][:]));self.assertEqual(d['recipes']['R1']['status'],'hold_invalid');self.assertEqual(d['recipes']['R1']['ingredients'],[])
        d=self.mutate(n,1,lambda x:x[1].__setitem__(3,''));self.assertIsNone(d['recipes']['R1']['scale_factor'])
    def test_recipe_mismatched_unit_and_decimal_factor(self):
        n='recipe_yield_proportion_scale';d=self.mutate(n,0,lambda x:x[1].__setitem__(6,'ml'));self.assertEqual(d['recipes']['R1']['status'],'hold_incomparable_yield')
        d=self.result(n);self.assertEqual(d['recipes']['R5']['ingredients'][0]['scaled_quantity'],'10.000000')
    def test_batch_future_and_duplicate_negative(self):
        n='kitchen_batch_observed_yield_variance'
        d=self.mutate(n,1,lambda x:x[1].__setitem__(6,'2027-01-01T12:00:01Z'));self.assertEqual(d['batches']['B1']['status'],'hold_invalid');self.assertIsNone(d['batches']['B1']['actual_qty'])
        d=self.mutate(n,1,lambda x:x.append(x[1][:]));self.assertEqual(d['batches']['B1']['status'],'hold_duplicate_batch')
    def test_batch_exact_cutoff_and_zero(self):
        n='kitchen_batch_observed_yield_variance'
        d=self.mutate(n,1,lambda x:x[3].__setitem__(6,CUTOFF));self.assertEqual(d['batches']['B3']['actual_qty'],'0.000000');self.assertEqual(d['batches']['B3']['signed_variance'],'-10.000000')
    def test_scenario_duplicate_requirement_denominator_unknown(self):
        n='language_scenario_intent_evidence'
        d=self.mutate(n,1,lambda x:x.append(x[1][:]));self.assertIsNone(d['attempts']['A1']['assessment_coverage']);self.assertEqual(d['attempts']['A1']['status'],'hold_invalid')
        d=self.mutate(n,2,lambda x:x.append(x[1][:]));self.assertEqual(d['attempts']['A1']['intents'][0]['status'],'hold_duplicate_intent');self.assertEqual(d['attempts']['A1']['verified_assessed_count'],2)
    def test_correction_replay_and_temporal_conflict(self):
        n='language_correction_recurrence_check'
        d=self.mutate(n,1,lambda x:x[1].__setitem__(4,'CTX0'));self.assertEqual(d['corrections']['C1']['observations'][0]['status'],'hold_replayed_context')
        d=self.mutate(n,1,lambda x:x[2].__setitem__(5,'2027-01-01T13:00Z'));self.assertEqual(d['corrections']['C1']['observations'][1]['status'],'hold_invalid')
        d=self.mutate(n,1,lambda x:x[2].__setitem__(4,'CTX1'));self.assertEqual(d['corrections']['C1']['assessed_count'],0)
    def test_gauge_version_and_positive_span(self):
        n='knitting_swatch_gauge_comparison'
        d=self.mutate(n,1,lambda x:x[1].__setitem__(2,'V0'));self.assertIsNone(d['swatches']['S1']['comparison']);self.assertEqual(d['swatches']['S1']['status'],'hold_version_or_unit')
        d=self.mutate(n,0,lambda x:x[1].__setitem__(6,'0'));self.assertEqual(d['swatches']['S1']['status'],'hold_invalid')
    def test_section_overlap_unknown_and_bounds(self):
        n='knitting_section_row_progress_reconcile'
        d=self.mutate(n,1,lambda x:x[2].__setitem__(4,'5'));self.assertIsNone(d['sections']['S1']['completed_rows'])
        d=self.mutate(n,1,lambda x:x[7].__setitem__(3,'unknown'));self.assertEqual(d['sections']['S4']['status'],'unknown_recorded');self.assertIsNone(d['sections']['S4']['completion_fraction'])
        d=self.mutate(n,1,lambda x:x[2].__setitem__(5,'11'));self.assertEqual(d['sections']['S1']['status'],'hold_invalid')
if __name__=='__main__':unittest.main()
