"""Actual stand-alone CLI subprocess regression cases; no real data."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'garden-harvest-container-net-weight-reconcile': ('garden_harvest_container_net_weight_reconcile', ['garden-harvest-container-net-weight-reconcile.batches.csv', 'garden-harvest-container-net-weight-reconcile.required.csv', 'garden-harvest-container-net-weight-reconcile.observations.csv']), 'garden-harvest-disposition-quantity-reconcile': ('garden_harvest_disposition_quantity_reconcile', ['garden-harvest-disposition-quantity-reconcile.batches.csv', 'garden-harvest-disposition-quantity-reconcile.dispositions.csv']), 'translation-word-count-category-total-reconcile': ('translation_word_count_category_total_reconcile', ['translation-word-count-category-total-reconcile.reports.csv', 'translation-word-count-category-total-reconcile.required.csv', 'translation-word-count-category-total-reconcile.observations.csv']), 'translation-glossary-required-term-review-coverage': ('translation_glossary_required_term_review_coverage', ['translation-glossary-required-term-review-coverage.required.csv', 'translation-glossary-required-term-review-coverage.observations.csv']), 'art-commission-stage-version-sequence-audit': ('art_commission_stage_version_sequence_audit', ['art-commission-stage-version-sequence-audit.required.csv', 'art-commission-stage-version-sequence-audit.observations.csv']), 'art-edition-number-delivery-audit': ('art_edition_number_delivery_audit', ['art-edition-number-delivery-audit.editions.csv', 'art-edition-number-delivery-audit.required.csv', 'art-edition-number-delivery-audit.observations.csv'])}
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
    def test_harvest_net(self):
        slug="garden-harvest-container-net-weight-reconcile"
        for fn in [lambda d:d[0].update(gross=""),lambda d:d[0].update(tare="5"),lambda d:d[0].update(mass_unit="g"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(revision="v9"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,2,fn);self.assertIsNone(v["batches"][0]["calculated_net"]);self.assertEqual(v["batches"][0]["required"],2)
        v=changed(slug,1,lambda d:d[0].update(container_admin=""));self.assertEqual(v["batches"][0]["required"],2);self.assertEqual(v["batches"][0]["recorded"],1)
        v=changed(slug,2,lambda d:d[0].update(gross="1"));self.assertEqual(v["batches"][0]["calculated_net"],"0.000000");self.assertEqual(v["batches"][0]["difference"],"-3.500000")
    def test_disposition(self):
        slug="garden-harvest-disposition-quantity-reconcile"
        for fn in [lambda d:d[0].update(amount="1.5"),lambda d:d[0].update(unit="kg"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(category="unknown"),lambda d:d[0].update(amount=""),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,1,fn);self.assertIsNone(v["batches"][0]["allocated"])
        v=changed(slug,0,lambda d:d[1].update(zero_events_affirmed="no"));self.assertIsNone(v["batches"][1]["allocated"])
        v=changed(slug,1,lambda d:d[0].update(amount="0"));self.assertEqual(v["batches"][0]["allocated"],"3.000000")
    def test_word_count(self):
        slug="translation-word-count-category-total-reconcile"
        for fn in [lambda d:d[0].update(report_id="REP9"),lambda d:d[0].update(word_count=""),lambda d:d.append(d[0].copy()),lambda d:d[0].update(category="unknown"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,2,fn);self.assertIsNone(v["reports"][0]["sum_words"])
        v=changed(slug,1,lambda d:d[0].update(category_admin=""));self.assertEqual(v["reports"][0]["required_categories"],3);self.assertEqual(v["reports"][0]["recorded_categories"],2)
        v=changed(slug,2,lambda d:d[0].update(word_count="0"));self.assertEqual(v["reports"][0]["difference"],-60)
    def test_glossary(self):
        slug="translation-glossary-required-term-review-coverage"
        for fn in [lambda d:d[0].update(glossary_revision="gv9"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(outcome="unknown")]:
            v=changed(slug,1,fn);self.assertEqual(v["reviewed"],1);self.assertEqual(v["required"],4)
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["required"],4);self.assertEqual(v["reviewed"],1)
        v=changed(slug,0,lambda d:d[0].update(term_key=""));self.assertEqual(v["required"],3);self.assertIsNone(v["review_coverage"])
    def test_stage(self):
        slug="art-commission-stage-version-sequence-audit"
        for fn in [lambda d:d[0].update(state="rework"),lambda d:d[0].update(observed_at="2027-01-01T10:30:00+00:00"),lambda d:d[0].update(observed_at=d[1]["observed_at"]),lambda d:d.append(d[0].copy()),lambda d:d[0].update(revision="v9")]:
            v=changed(slug,1,fn);self.assertLess(v["commissions"][0]["accepted_in_sequence"],2)
        v=changed(slug,0,lambda d:d[2].update(baseline_admin="A3"));self.assertEqual(v["commissions"][0]["accepted_in_sequence"],4);self.assertEqual(v["commissions"][0]["status"],"documented_sequence")
        v=changed(slug,0,lambda d:d[1].update(position="1"));self.assertEqual(v["commissions"][0]["accepted_in_sequence"],0)
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["commissions"][0]["required_stages"],4);self.assertEqual(v["commissions"][0]["accepted_in_sequence"],0)
    def test_edition(self):
        slug="art-edition-number-delivery-audit"
        for fn in [lambda d:d[0].update(revision="v9"),lambda d:d.append({**d[0],"number_key":"01","issue_id":"O9","evidence":"o9"}),lambda d:d[0].update(observed_state="void"),lambda d:d[0].update(number_key="0"),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00")]:
            v=changed(slug,2,fn);self.assertEqual(v["editions"][0]["matched"],0)
        v=changed(slug,1,lambda d:d[0].update(number_admin=""));self.assertEqual(v["editions"][0]["required_keys"],3);self.assertEqual(v["editions"][0]["matched"],0)
        v=changed(slug,1,lambda d:d[0].update(number_key=""));self.assertEqual(v["editions"][0]["required_keys"],2);self.assertIsNone(v["editions"][0]["coverage"])
        v=changed(slug,1,lambda d:d.append({k:"" for k in d[0]}));self.assertEqual(v["editions"][0]["required_keys"],3)
if __name__=="__main__":unittest.main()
