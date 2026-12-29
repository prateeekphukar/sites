"""Real CLI comparisons and deliberate invalid synthetic inputs."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent; S=ROOT/'samples'; CUTOFF='2027-01-01T12:00Z'
CASE={
 'product_photo_shot_variant_coverage':['shot-requirements.csv','shot-captures.csv'],
 'photo_selected_export_variant_reconcile':['export-sources.csv','export-requirements.csv','export-observed.csv'],
 'subtitle_cue_interval_conflict_audit':['subtitle-tracks.csv','subtitle-cues.csv'],
 'subtitle_localization_cue_mapping_coverage':['mapping-jobs.csv','mapping-source.csv','mapping-target.csv','cue-mappings.csv'],
 'print_raster_effective_density_check':['density-requirements.csv','density-placements.csv'],
 'print_page_trim_bleed_margin_reconcile':['page-requirements.csv','page-boxes.csv'],
}
def cli(name,paths=None,cutoff=CUTOFF):
    return subprocess.run([sys.executable,'-B',str(ROOT/(name+'.py')),*map(str,paths or [S/p for p in CASE[name]]),'--as-of',cutoff],capture_output=True,text=True)
class EvidenceReviewTests(unittest.TestCase):
    def result(self,name,paths=None):
        r=cli(name,paths); self.assertEqual(r.returncode,0,r.stderr);return json.loads(r.stdout)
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
    def test_shot_conflicting_required_and_duplicate_capture(self):
        n='product_photo_shot_variant_coverage'
        def conflict(x):
            q=x[1][:];q[5]='no';x.append(q)
        d=self.mutate(n,0,conflict);self.assertIsNone(d['coverage_fraction']);self.assertFalse(d['all_aligned'])
        d=self.mutate(n,1,lambda x:x.append(x[1][:]));self.assertEqual(d['required_capture_records'],0);self.assertFalse(d['all_aligned'])
    def test_export_duplicate_and_preapproval(self):
        n='photo_selected_export_variant_reconcile'
        d=self.mutate(n,2,lambda x:x.append(x[1][:]));self.assertEqual(d['renditions'][0]['status'],'hold_duplicate_or_missing_master')
        d=self.mutate(n,2,lambda x:x[1].__setitem__(7,'2027-01-01T08:59Z'));self.assertEqual(d['renditions'][0]['status'],'hold_invalid')
    def test_interval_all_pairs_and_adjacency(self):
        n='subtitle_cue_interval_conflict_audit'
        d=self.result(n);self.assertEqual(len(d['tracks']['T1']['overlap_pairs']),3);self.assertEqual(d['tracks']['T2']['overlap_pairs'],[])
        d=self.mutate(n,1,lambda x:x[6].__setitem__(3,'3999'));self.assertEqual(d['tracks']['T2']['overlap_pairs'][0]['overlap_duration_ms'],1)
    def test_interval_duplicate_and_out_of_bounds(self):
        n='subtitle_cue_interval_conflict_audit'
        d=self.mutate(n,1,lambda x:x.append(x[1][:]));self.assertEqual(d['tracks']['T1']['status'],'held_cues_present');self.assertEqual(len(d['tracks']['T1']['overlap_pairs']),1)
        d=self.mutate(n,1,lambda x:x[6].__setitem__(4,'8001'));self.assertEqual(d['tracks']['T2']['status'],'held_cues_present')
    def test_mapping_wrong_source_version_and_target_merge(self):
        n='subtitle_localization_cue_mapping_coverage'
        d=self.mutate(n,3,lambda x:x[1].__setitem__(2,'V0'));self.assertEqual(d['jobs']['J1']['required_coverage'],'0.500000');self.assertIn('T1',d['jobs']['J1']['target_without_valid_mapping'])
        d=self.mutate(n,3,lambda x:x[2].__setitem__(5,'T1'));self.assertEqual(d['jobs']['J1']['covered_required_cues'],0)
    def test_mapping_duplicate_inventory_unknown_denominator(self):
        d=self.mutate('subtitle_localization_cue_mapping_coverage',1,lambda x:x.append(x[1][:]));self.assertIsNone(d['jobs']['J1']['required_coverage']);self.assertEqual(d['jobs']['J1']['status'],'hold_invalid_inventory')
    def test_density_zero_and_exact_boundary(self):
        n='print_raster_effective_density_check'
        d=self.mutate(n,1,lambda x:x[1].__setitem__(4,'0'));self.assertIsNone(d['placements']['P1']['metrics'])
        d=self.mutate(n,1,lambda x:x[1].__setitem__(6,'4.000001'));self.assertFalse(d['placements']['P1']['metrics']['x_meets_entered_minimum'])
        d=self.mutate(n,1,lambda x:x[2].__setitem__(4,'1200'));self.assertEqual(d['placements']['P2']['metrics']['ppi_x'],'300.000000')
    def test_trim_tolerance_and_negative_margin(self):
        n='print_page_trim_bleed_margin_reconcile'
        d=self.mutate(n,0,lambda x:x[3].__setitem__(5,'1'));self.assertEqual(d['pages']['P3']['status'],'meets_entered_requirements')
        d=self.mutate(n,1,lambda x:x[1].__setitem__(8,'1'));q=d['pages']['P1'];self.assertFalse(q['metrics']['bleed_contains_trim']);self.assertEqual(q['metrics']['bleed_deficits']['left'],'4.000000')
        d=self.mutate(n,1,lambda x:x[1].__setitem__(6,'0'));self.assertIsNone(d['pages']['P1']['metrics'])
if __name__=='__main__':unittest.main()
