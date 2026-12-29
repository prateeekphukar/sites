"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'bread-starter-hydration-substitution-equivalence-audit': ('bread_starter_hydration_substitution_equivalence_audit', ['bread-starter-hydration-substitution-equivalence-audit.authorities.csv', 'bread-starter-hydration-substitution-equivalence-audit.records.csv']), 'bread-total-flour-basis-hydration-salt-audit': ('bread_total_flour_basis_hydration_salt_audit', ['bread-total-flour-basis-hydration-salt-audit.authorities.csv', 'bread-total-flour-basis-hydration-salt-audit.records.csv']), 'bread-inverse-total-mass-percentage-closure-audit': ('bread_inverse_total_mass_percentage_closure_audit', ['bread-inverse-total-mass-percentage-closure-audit.authorities.csv', 'bread-inverse-total-mass-percentage-closure-audit.records.csv']), 'bread-flour-class-including-starter-residual-audit': ('bread_flour_class_including_starter_residual_audit', ['bread-flour-class-including-starter-residual-audit.authorities.csv', 'bread-flour-class-including-starter-residual-audit.records.csv']), 'bread-two-stage-component-conservation-ledger': ('bread_two_stage_component_conservation_ledger', ['bread-two-stage-component-conservation-ledger.authorities.csv', 'bread-two-stage-component-conservation-ledger.records.csv']), 'bread-feed-ratio-integer-reserve-closure-audit': ('bread_feed_ratio_integer_reserve_closure_audit', ['bread-feed-ratio-integer-reserve-closure-audit.authorities.csv', 'bread-feed-ratio-integer-reserve-closure-audit.records.csv'])}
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
    def test_equivalence(self):
        s="bread-starter-hydration-substitution-equivalence-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_fresh_water="300"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["flour_equal"],r["result"]["water_equal"]),("held",True,False))
        r=changed(s,1,lambda d:d[0].update(claimed_new_mass="170",claimed_fresh_water="285"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["flour_equal"],r["result"]["water_equal"]),("held",False,True))
        r=changed(s,1,lambda d:d[0].update(new_hydration_bps="0",claimed_new_mass="100",claimed_fresh_water="370"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(old_starter_mass="171"),lambda d:d[0].update(new_hydration_bps="1"),lambda d:d[0].update(old_fresh_water="0"),lambda d:d[0].update(claimed_new_mass="201"),lambda d:d[0].update(unit="kg"),lambda d:d[0].update(old_hydration_bps="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_basis(self):
        s="bread-total-flour-basis-hydration-salt-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_hydration_bps="7000",claimed_salt_bps="225"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["hydration_bps_floor"]),("held",7333))
        r=changed(s,1,lambda d:d[0].update(claimed_total_flour="400"))["scopes"][0]
        self.assertEqual(r["status"],"held")
        r=changed(s,1,lambda d:d[0].update(flour="0",claimed_total_flour="50",claimed_hydration_bps="66000",claimed_salt_bps="1800"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["added_only_hydration_bps"]),("aligned",None))
        r=changed(s,1,lambda d:d[0].update(water="0",starter_water="0",salt="0",claimed_total_water="0",claimed_hydration_bps="0",claimed_salt_bps="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(flour="0",starter_flour="0"),lambda d:d[0].update(starter_water=""),lambda d:d[0].update(salt="-1"),lambda d:d[0].update(unit="kg")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_inverse(self):
        s="bread-inverse-total-mass-percentage-closure-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_water="701",claimed_extra="79"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["claimed_sum"]),("held",1800))
        r=changed(s,1,lambda d:d[0].update(total_mass="1000",hydration_bps="0",salt_bps="0",extra_bps="0",claimed_water="0",claimed_salt="0",claimed_extra="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(total_mass="1801"),lambda d:d[0].update(total_mass="0"),lambda d:d[0].update(extra_bps=""),lambda d:d[0].update(salt_bps="-1"),lambda d:d[0].update(unit="kg")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_class(self):
        s="bread-flour-class-including-starter-residual-audit"
        r=changed(s,1,lambda d:d[0].update(starter_a="200"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["fresh_a_signed"],r["result"]["fresh_total_signed"]),("held",-50,250))
        r=changed(s,1,lambda d:d[0].update(claimed_fresh_a="51",claimed_fresh_b="299"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["claimed_fresh_total"]),("held",350))
        r=changed(s,1,lambda d:d[0].update(class_a_bps="0",starter_a="0",claimed_fresh_a="0",claimed_fresh_b="450",claimed_fresh_total="450"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(class_a_bps="1"),lambda d:d[0].update(class_a_bps="10001"),lambda d:d[0].update(starter_a=""),lambda d:d[0].update(total_flour="0"),lambda d:d[0].update(unit="kg")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_stages(self):
        s="bread-two-stage-component-conservation-ledger"
        r=changed(s,1,lambda d:d[0].update(claimed_post_flour="129"))["scopes"][0]
        self.assertEqual((r["status"],[x["matches"] for x in r["result"]["stages"]],r["result"]["final_flour"]),("held",[False,True],110))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[1].update(remove_flour="0",add_flour="0",remove_water="0",add_water="0",claimed_post_flour="130",claimed_post_water="90"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(remove_flour="101"),lambda d:d[1].update(remove_water="91"),lambda d:d[1].update(stage="1"),lambda d:d[1].update(observed_at="2027-01-01T09:30:00+00:00"),lambda d:d[1].update(add_water=""),lambda d:d[1].update(unit="kg")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_ratio(self):
        s="bread-feed-ratio-integer-reserve-closure-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_a="51",claimed_b="99"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["derived_total"]),("held",250))
        r=changed(s,1,lambda d:d[0].update(used="201",reserved="50"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["leftover_signed"]),("held",-1))
        r=changed(s,1,lambda d:d[0].update(used="0",reserved="0",claimed_leftover="250"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(total="251"),lambda d:d[0].update(total="0"),lambda d:d[0].update(ratio_a="0"),lambda d:d[0].update(reserved=""),lambda d:d[0].update(unit="kg")]:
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
