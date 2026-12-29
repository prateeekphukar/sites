"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'floral-loss-basis-grossup-vs-additive-audit': ('floral_loss_basis_grossup_vs_additive_audit', ['floral-loss-basis-grossup-vs-additive-audit.authorities.csv', 'floral-loss-basis-grossup-vs-additive-audit.records.csv']), 'floral-two-bunch-size-bounded-cover-claim-audit': ('floral_two_bunch_size_bounded_cover_claim_audit', ['floral-two-bunch-size-bounded-cover-claim-audit.authorities.csv', 'floral-two-bunch-size-bounded-cover-claim-audit.records.csv']), 'floral-two-variety-zero-remainder-cycle-audit': ('floral_two_variety_zero_remainder_cycle_audit', ['floral-two-variety-zero-remainder-cycle-audit.authorities.csv', 'floral-two-variety-zero-remainder-cycle-audit.records.csv']), 'floral-integer-substitution-ratio-residual-audit': ('floral_integer_substitution_ratio_residual_audit', ['floral-integer-substitution-ratio-residual-audit.authorities.csv', 'floral-integer-substitution-ratio-residual-audit.records.csv']), 'floral-balanced-stem-count-quotient-remainder-audit': ('floral_balanced_stem_count_quotient_remainder_audit', ['floral-balanced-stem-count-quotient-remainder-audit.authorities.csv', 'floral-balanced-stem-count-quotient-remainder-audit.records.csv']), 'floral-two-role-flex-pool-coverage-bound-audit': ('floral_two_role_flex_pool_coverage_bound_audit', ['floral-two-role-flex-pool-coverage-bound-audit.authorities.csv', 'floral-two-role-flex-pool-coverage-bound-audit.records.csv'])}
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
    def test_loss(self):
        s="floral-loss-basis-grossup-vs-additive-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_grossup="99",claimed_gap="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["grossup"]),("held",100))
        r=changed(s,1,lambda d:d[0].update(loss_bps="0",claimed_additive="90",claimed_grossup="90",claimed_gap="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(net_count="0",claimed_additive="0",claimed_grossup="0",claimed_gap="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(loss_bps="10000"),lambda d:d[0].update(net_count="-1"),lambda d:d[0].update(net_count="1000001"),lambda d:d[0].update(claimed_gap=""),lambda d:d[0].update(unit="g")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_cover(self):
        s="floral-two-bunch-size-bounded-cover-claim-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_i="3",claimed_j="1",claimed_total="35",claimed_excess="6"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["i"],r["result"]["j"]),("held",1,2))
        r=changed(s,0,lambda d:d[0].update(demand="0",claimed_i="0",claimed_j="0",claimed_total="0",claimed_excess="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,0,lambda d:d[0].update(demand="100",claimed_i="",claimed_j="",claimed_total="",claimed_excess="",claimed_feasible="no"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["i"],r["result"]["feasible"]),("held",None,False))
        r=changed(s,1,lambda d:d[0].update(cap="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["i"],r["result"]["j"]),("held",0,3))
        for mutation in [lambda d:d[1].update(pack="A"),lambda d:d[1].update(size="0"),lambda d:d[1].update(cap="7"),lambda d:d[1].update(unit="g"),lambda d:d[1].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        for mutation in [lambda d:d[0].update(pack_b="A"),lambda d:d[0].update(claimed_i="")]:
            self.assertIsNone(changed(s,0,mutation)["scopes"][0]["result"])
    def test_cycle(self):
        s="floral-two-variety-zero-remainder-cycle-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_lcm="8"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["lcm"]),("held",15))
        r=changed(s,1,lambda d:d[1].update(per_design="6",per_bunch="10"))["scopes"][0]
        self.assertEqual((r["result"]["cycle_b"],r["result"]["lcm"],r["result"]["bunch_b"]),(5,5,3))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[1].update(variety="A"),lambda d:d[1].update(per_design="0"),lambda d:d[1].update(per_bunch="1001"),lambda d:d[1].update(per_bunch=""),lambda d:d[1].update(unit="g")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_ratio(self):
        s="floral-integer-substitution-ratio-residual-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_unmet="0",claimed_unused="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["unmet"],r["result"]["unused"]),("held",3,1))
        r=changed(s,1,lambda d:d[1].update(count="0"))["scopes"][0]
        self.assertEqual((r["result"]["batches"],r["result"]["unmet"]),(0,9))
        r=changed(s,1,lambda d:d[0].update(count="17"))["scopes"][0]
        self.assertEqual((r["result"]["batches"],r["result"]["unmet"],r["result"]["unused"]),(0,0,10))
        for mutation in [lambda d:d[0].update(count="18"),lambda d:d[1].update(alias="P"),lambda d:d[1].update(role="PRIMARY"),lambda d:d[1].update(count=""),lambda d:d[1].update(unit="g")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(required_ratio="0"))["scopes"][0]["result"])
    def test_balance(self):
        s="floral-balanced-stem-count-quotient-remainder-audit"
        r=changed(s,1,lambda d:d[0].update(upper="5",claimed_within="no"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["within"]),("held",False))
        r=changed(s,1,lambda d:d[0].update(total="40",claimed_remainder="0",claimed_low_count="8",claimed_high_count="0",claimed_max="5"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(total="0",lower="0",claimed_quotient="0",claimed_remainder="0",claimed_low_count="8",claimed_high_count="0",claimed_max="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(group_count="0"),lambda d:d[0].update(lower="7"),lambda d:d[0].update(total="-1"),lambda d:d[0].update(claimed_low_count=""),lambda d:d[0].update(unit="g")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_flex(self):
        s="floral-two-role-flex-pool-coverage-bound-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_uncovered="0",claimed_covered="19"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["uncovered"]),("held",4))
        r=changed(s,1,lambda d:d[2].update(supply="9"))["scopes"][0]
        self.assertEqual((r["result"]["uncovered"],r["result"]["covered"]),(0,19))
        with tempfile.TemporaryDirectory() as td:
            paths=[]
            for index,name in enumerate(SPECS[s][1]):
                with (ROOT/"samples"/name).open(newline="") as f:
                    rd=csv.DictReader(f);data=list(rd);fields=rd.fieldnames
                if index==0:data[0].update(claimed_uncovered="0",claimed_covered="19")
                else:data[2].update(supply="9")
                path=Path(td)/name
                with path.open("w",newline="") as f:
                    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(data)
                paths.append(path)
            rr=invoke(s,paths);self.assertEqual(rr.returncode,0,rr.stderr)
            r=json.loads(rr.stdout)["scopes"][0]
            self.assertEqual((r["status"],r["result"]["uncovered"]),("aligned",0))
        for mutation in [lambda d:d[2].update(alias="B"),lambda d:d[2].update(demand="0"),lambda d:d[2].update(supply=""),lambda d:d[2].update(evidence="receipt-R1"),lambda d:d[1].update(demand="-1"),lambda d:d[2].update(unit="g")]:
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
