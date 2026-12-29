"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'booklet-fixed-vs-minimal-signature-padding-audit': ('booklet_fixed_vs_minimal_signature_padding_audit', ['booklet-fixed-vs-minimal-signature-padding-audit.authorities.csv', 'booklet-fixed-vs-minimal-signature-padding-audit.records.csv']), 'booklet-saddle-sheet-four-position-claim-audit': ('booklet_saddle_sheet_four_position_claim_audit', ['booklet-saddle-sheet-four-position-claim-audit.authorities.csv', 'booklet-saddle-sheet-four-position-claim-audit.records.csv']), 'booklet-three-section-side-parity-offset-audit': ('booklet_three_section_side_parity_offset_audit', ['booklet-three-section-side-parity-offset-audit.authorities.csv', 'booklet-three-section-side-parity-offset-audit.records.csv']), 'booklet-three-leaf-two-pass-permutation-audit': ('booklet_three_leaf_two_pass_permutation_audit', ['booklet-three-leaf-two-pass-permutation-audit.authorities.csv', 'booklet-three-leaf-two-pass-permutation-audit.records.csv']), 'booklet-three-signature-complete-set-yield-audit': ('booklet_three_signature_complete_set_yield_audit', ['booklet-three-signature-complete-set-yield-audit.authorities.csv', 'booklet-three-signature-complete-set-yield-audit.records.csv']), 'booklet-six-position-visible-folio-prefix-audit': ('booklet_six_position_visible_folio_prefix_audit', ['booklet-six-position-visible-folio-prefix-audit.authorities.csv', 'booklet-six-position-visible-folio-prefix-audit.records.csv'])}
ADVERSARIAL=[('booklet-fixed-vs-minimal-signature-padding-audit', 1, 'booklet-fixed-vs-minimal-signature-padding-audit.records.adversarial.csv', 'booklet-fixed-vs-minimal-signature-padding-audit.adversarial.expected.json'), ('booklet-saddle-sheet-four-position-claim-audit', 1, 'booklet-saddle-sheet-four-position-claim-audit.records.adversarial.csv', 'booklet-saddle-sheet-four-position-claim-audit.adversarial.expected.json'), ('booklet-three-section-side-parity-offset-audit', 1, 'booklet-three-section-side-parity-offset-audit.records.adversarial.csv', 'booklet-three-section-side-parity-offset-audit.adversarial.expected.json'), ('booklet-three-leaf-two-pass-permutation-audit', 1, 'booklet-three-leaf-two-pass-permutation-audit.records.adversarial.csv', 'booklet-three-leaf-two-pass-permutation-audit.adversarial.expected.json'), ('booklet-three-signature-complete-set-yield-audit', 1, 'booklet-three-signature-complete-set-yield-audit.records.adversarial.csv', 'booklet-three-signature-complete-set-yield-audit.adversarial.expected.json'), ('booklet-six-position-visible-folio-prefix-audit', 1, 'booklet-six-position-visible-folio-prefix-audit.records.adversarial.csv', 'booklet-six-position-visible-folio-prefix-audit.adversarial.expected.json')]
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
    def test_adversarial_fixtures(self):
        for s,index,name,exp in ADVERSARIAL:
            paths=[ROOT/"samples"/f for f in SPECS[s][1]]
            paths[index]=ROOT/"samples"/name
            r=invoke(s,paths);self.assertEqual(r.returncode,0,r.stderr)
            self.assertEqual(json.loads(r.stdout),json.loads((ROOT/"samples"/exp).read_text()))
    def test_padding(self):
        s="booklet-fixed-vs-minimal-signature-padding-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_fixed_total="40",claimed_fixed_blank="3",claimed_fixed_sheets="10"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["fixed_total"]),("held",48))
        r=changed(s,1,lambda d:d[0].update(pages="32",claimed_r="0",claimed_signatures="2",claimed_minimal_total="32",claimed_minimal_blank="0",claimed_minimal_sheets="8",claimed_fixed_total="32",claimed_fixed_blank="0",claimed_fixed_sheets="8"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(pages="1"))["scopes"][0]
        self.assertEqual((r["result"]["minimal_total"],r["result"]["fixed_total"]),(4,16))
        for mutation in [lambda d:d[0].update(signature_size="10"),lambda d:d[0].update(pages="0"),lambda d:d[0].update(signature_size="68"),lambda d:d[0].update(claimed_q=""),lambda d:d[0].update(unit="count")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_sheet(self):
        s="booklet-saddle-sheet-four-position-claim-audit"
        r=changed(s,1,lambda d:(d[0].update(observed_page="19"),d[1].update(observed_page="26")))["scopes"][0]
        self.assertEqual(r["result"]["mismatches"],2)
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,0,lambda d:d[0].update(sheet_index="1"))["scopes"][0]
        self.assertEqual(r["result"]["expected"],{"FL":28,"FR":17,"BL":18,"BR":27})
        for mutation in [lambda d:d[0].update(position="FR"),lambda d:d[0].update(observed_page="19"),lambda d:d[0].update(observed_page=""),lambda d:d[0].update(evidence="receipt-FR")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        for mutation in [lambda d:d[0].update(sheet_index="4"),lambda d:d[0].update(signature_size="10"),lambda d:d[0].update(orientation="RTL")]:
            self.assertIsNone(changed(s,0,mutation)["scopes"][0]["result"])
    def test_parity(self):
        s="booklet-three-section-side-parity-offset-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_start="2"))["scopes"][0]
        self.assertEqual((r["status"],[x["matches"] for x in r["result"]["sections"]]),("held",[False,True,True]))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,0,lambda d:d[0].update(start="3",claimed_total_blanks="1"))["scopes"][0]
        self.assertEqual((r["result"]["total_blanks"],r["result"]["next"]),(1,13))
        for mutation in [lambda d:d[0].update(length="0"),lambda d:d[1].update(position="1"),lambda d:d[1].update(section="A"),lambda d:d[1].update(side="LEFT"),lambda d:d[1].update(claimed_blank="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_permutation(self):
        s="booklet-three-leaf-two-pass-permutation-audit"
        r=changed(s,1,lambda d:(d[1].update(second_alias="A"),d[2].update(second_alias="B")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["matches"]),("held",1))
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(first_alias="B"),lambda d:d[0].update(second_alias="X"),lambda d:d[0].update(second_receipt="first-A"),lambda d:d[0].update(first_receipt=""),lambda d:d[0].update(position="2"),lambda d:d[0].update(unit="pages")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_yield(self):
        s="booklet-three-signature-complete-set-yield-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_complete="5",claimed_short="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["complete"]),("held",4))
        r=changed(s,1,lambda d:d[1].update(held="0"))["scopes"][0]
        self.assertEqual((r["result"]["complete"],r["result"]["short"]),(5,0))
        r=changed(s,1,lambda d:d[1].update(total="0",held="0"))["scopes"][0]
        self.assertEqual((r["result"]["complete"],r["result"]["short"]),(0,5))
        for mutation in [lambda d:d[0].update(held="8"),lambda d:d[1].update(signature="A"),lambda d:d[1].update(total=""),lambda d:d[1].update(claimed_leftover=""),lambda d:d[1].update(unit="pages")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_folio(self):
        s="booklet-six-position-visible-folio-prefix-audit"
        r=changed(s,1,lambda d:d[3].update(observed="8"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["mismatches"]),("held",1))
        r=changed(s,1,lambda d:d[1].update(observed="8"))["scopes"][0]
        self.assertEqual(r["result"]["mismatches"],1)
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(visible="2"),lambda d:d[1].update(observed=""),lambda d:d[1].update(observed="blank"),lambda d:d[1].update(position="1"),lambda d:d[1].update(evidence="receipt-R1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_inventory(self):
        for s in SPECS:
            for mutation in [lambda d:d[0].update(admin=""),lambda d:d[0].update(complete="no"),lambda d:d[0].update(expected="0"),lambda d:d[0].update(evidence="*")]:
                self.assertEqual(changed(s,0,mutation)["scopes"][0]["status"],"held")
            r=changed(s,1,lambda d:d[0].update(scope=""))
            self.assertFalse(r["summary"]["all_aligned"])
            self.assertTrue(any(x["scope"]=="" and x["status"]=="held" for x in r["scopes"]))
            self.assertEqual(changed(s,1,lambda d:d.append({k:"" for k in d[0]})),json.loads((ROOT/"samples"/(s+".expected.json")).read_text()))
if __name__=="__main__":unittest.main()
