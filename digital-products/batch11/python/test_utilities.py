"""Real CLI fixture checks plus adversarial synthetic CSV modifications."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent; S=ROOT/'samples'; CUTOFF='2027-01-01T12:00Z'
CASE={
 'seed_batch_emergence_observation':['seed-batches.csv','seed-observations.csv'],
 'seedling_stage_quantity_reconcile':['stage-opening.csv','stage-transfers.csv','stage-closing.csv'],
 'pet_sitter_routine_task_evidence':['routine-expected.csv','routine-observed.csv'],
 'pet_sitter_supply_handoff_readiness':['supply-requirements.csv','supply-handoffs.csv'],
 'workshop_consumable_kit_allocation':['workshop-plans.csv','workshop-requirements.csv','workshop-stock.csv'],
 'workshop_kit_component_completeness':['kit-register.csv','kit-bom.csv','kit-packed.csv'],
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
            with paths[index].open(newline='') as f: data=list(csv.reader(f))
            func(data)
            with p.open('w',newline='') as f: csv.writer(f).writerows(data)
            paths[index]=p
            return self.result(name,paths)
    def test_fixtures(self):
        for name in CASE:
            with self.subTest(name=name): self.assertEqual(self.result(name),json.loads((S/(name+'.expected.json')).read_text()))
    def test_naive_cutoff_fails(self):
        for name in CASE:
            with self.subTest(name=name): self.assertEqual(cli(name,cutoff='2027-01-01T12:00').returncode,2)
    def test_bad_headers_fail(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'bad.csv';p.write_text('bad,bad\n1,2\n')
            for name in CASE:
                with self.subTest(name=name): self.assertEqual(cli(name,[p,*[S/f for f in CASE[name][1:]]]).returncode,2)
    def test_emergence_decreasing_cumulative_held(self):
        d=self.mutate('seed_batch_emergence_observation',1,lambda x:x[2].__setitem__(3,'1'))
        self.assertEqual(d['batches']['B1']['status'],'hold_invalid'); self.assertIsNone(d['batches']['B1']['emergence_fraction'])
    def test_emergence_unknown_denominator_keeps_own_observation(self):
        d=self.mutate('seed_batch_emergence_observation',0,lambda x:x[1].__setitem__(2,''))
        b=d['batches']['B1']; self.assertEqual(b['status'],'hold_unknown_sown_count'); self.assertEqual(b['observed_emerged_count'],4);self.assertIsNone(b['emergence_fraction']);self.assertEqual(b['future_observations_excluded'],1)
    def test_emergence_duplicate_id_held(self):
        d=self.mutate('seed_batch_emergence_observation',1,lambda x:x.append(x[1][:]));self.assertEqual(d['batches']['B1']['status'],'hold_invalid')
    def test_stage_duplicate_and_missing_zero_count_not_pass(self):
        d=self.mutate('seedling_stage_quantity_reconcile',1,lambda x:x.append(x[1][:]));self.assertEqual(d['cohorts']['C1']['status'],'hold_invalid')
        d=self.mutate('seedling_stage_quantity_reconcile',2,lambda x:x.__delitem__(1));self.assertEqual(d['cohorts']['C1']['status'],'review_difference')
    def test_routine_duplicate_and_future_no_false_done(self):
        n='pet_sitter_routine_task_evidence'
        d=self.mutate(n,1,lambda x:x.append(x[1][:]));self.assertEqual(next(q['status'] for q in d['occurrences'] if q['pet_alias']=='P1' and q['task_key']=='wash_bowl'),'hold_duplicate_occurrence')
        d=self.mutate(n,1,lambda x:x[1].__setitem__(5,'2027-01-01T11:00Z'));self.assertEqual(next(q['status'] for q in d['occurrences'] if q['pet_alias']=='P1' and q['task_key']=='wash_bowl'),'hold_invalid')
    def test_supply_dup_and_wrong_source(self):
        n='pet_sitter_supply_handoff_readiness'
        d=self.mutate(n,1,lambda x:x.append(x[1][:]));self.assertEqual(next(q['status'] for q in d['handoff_items'] if q['item_key']=='waste_bags'),'hold_duplicate_occurrence')
        d=self.mutate(n,1,lambda x:x[1].__setitem__(6,'S-Z'));self.assertEqual(next(q['status'] for q in d['handoff_items'] if q['item_key']=='waste_bags'),'hold_source_mismatch')
    def test_workshop_version_and_reservation_overcommit(self):
        n='workshop_consumable_kit_allocation'
        d=self.mutate(n,1,lambda x:x[1].__setitem__(2,'V0'));self.assertIn('P1',d['held_plan_ids']);self.assertFalse(d['all_allocated_on_paper']);self.assertTrue(all(q['required_qty'] is None for q in d['components']))
        d=self.mutate(n,2,lambda x:x[1].__setitem__(3,'11'));q=next(q for q in d['components'] if q['component_id']=='paper_sheet'); self.assertEqual(q['status'],'hold_invalid');self.assertIsNone(q['shortage_qty'])
    def test_kit_duplicate_and_empty_bom(self):
        n='workshop_kit_component_completeness'
        d=self.mutate(n,2,lambda x:x.append(x[1][:]));self.assertEqual(d['kits']['K1']['status'],'review_difference');self.assertTrue(any(x['status']=='hold_duplicate_component' for x in d['kits']['K1']['components']))
        d=self.mutate(n,1,lambda x:x.__delitem__(slice(1,None)));self.assertEqual(d['kits']['K1']['status'],'hold_no_required_bom');self.assertFalse(d['all_aligned'])
if __name__=='__main__':unittest.main()
