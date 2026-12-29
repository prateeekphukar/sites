"""Actual CLI subprocess tests, fabricated aliases only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'archive-accession-range-disposition-coverage': ('archive_accession_range_disposition_coverage', ['archive-accession-range-disposition-coverage.registers.csv', 'archive-accession-range-disposition-coverage.intervals.csv']), 'archive-multipart-parent-ordinal-coverage': ('archive_multipart_parent_ordinal_coverage', ['archive-multipart-parent-ordinal-coverage.parents.csv', 'archive-multipart-parent-ordinal-coverage.observations.csv']), 'archive-finding-aid-folder-version-crosswalk': ('archive_finding_aid_folder_version_crosswalk', ['archive-finding-aid-folder-version-crosswalk.folders.csv', 'archive-finding-aid-folder-version-crosswalk.current.csv', 'archive-finding-aid-folder-version-crosswalk.moves.csv']), 'genealogy-source-root-lineage-audit': ('genealogy_source_root_lineage_audit', ['genealogy-source-root-lineage-audit.questions.csv', 'genealogy-source-root-lineage-audit.roots.csv', 'genealogy-source-root-lineage-audit.citations.csv']), 'genealogy-search-window-union-coverage': ('genealogy_search_window_union_coverage', ['genealogy-search-window-union-coverage.windows.csv', 'genealogy-search-window-union-coverage.attempts.csv']), 'genealogy-assertion-variant-review-evidence': ('genealogy_assertion_variant_review_evidence', ['genealogy-assertion-variant-review-evidence.required.csv', 'genealogy-assertion-variant-review-evidence.observations.csv'])}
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
    def test_accession(self):
        slug="archive-accession-range-disposition-coverage"
        v=changed(slug,1,lambda d:d[0].update(interval_end="2"));self.assertEqual(v["registers"][0]["single_covered"],5);self.assertEqual(v["registers"][0]["status"],"documented_range")
        v=changed(slug,1,lambda d:d[1].update(state="issued"));self.assertEqual(v["registers"][0]["overlap_count"],1);self.assertEqual(v["registers"][0]["numbers"][2]["states"],["issued","issued"])
        v=changed(slug,1,lambda d:d[3].update(interval_start="3"));self.assertEqual(v["registers"][1]["status"],"documented_range")
        v=changed(slug,1,lambda d:d[0].update(interval_start="0"));self.assertEqual(v["registers"][0]["union_covered"],3)
        v=changed(slug,1,lambda d:d[0].update(interval_end="6"));self.assertEqual(v["registers"][0]["interval_records"][0]["status"],"hold_outside_range")
        v=changed(slug,1,lambda d:d.append(d[0].copy()));self.assertEqual(v["registers"][0]["union_covered"],3)
        v=changed(slug,0,lambda d:d[0].update(register_admin=""));self.assertEqual(v["registers"][0]["required_numbers"],5);self.assertIsNone(v["registers"][0]["gap_count"])
        v=changed(slug,0,lambda d:d[0].update(range_end="51"));self.assertIsNone(v["registers"][0]["required_numbers"])
        v=changed(slug,1,lambda d:d[0].update(recorded_at="2027-01-01T08:59:59+00:00"));self.assertEqual(v["registers"][0]["union_covered"],3)
    def test_multipart(self):
        slug="archive-multipart-parent-ordinal-coverage"
        v=changed(slug,1,lambda d:d[1].update(ordinal="2"));self.assertEqual(v["parents"][0]["status"],"complete_parent")
        v=changed(slug,1,lambda d:d[5].update(part_alias="PART6"));self.assertEqual(v["parents"][2]["status"],"complete_parent");self.assertEqual(v["parents"][3]["status"],"complete_parent")
        v=changed(slug,1,lambda d:d[2].update(ordinal="3"));self.assertEqual(v["parents"][1]["extra_ordinals"],[3]);self.assertEqual(v["parents"][1]["missing_ordinals"],[1])
        v=changed(slug,1,lambda d:d[2].update(parent="P-X"));self.assertEqual(next(x for x in v["parents"] if x["accession"]=="ACC1" and x["parent"]=="P2")["matched_ordinals"],1);self.assertEqual(next(x for x in v["parents"] if x["accession"]=="ACC1" and x["parent"]=="P-X")["status"],"hold_incomplete")
        v=changed(slug,1,lambda d:d[2].update(revision="v9"));self.assertEqual(v["parents"][1]["matched_ordinals"],1)
        v=changed(slug,1,lambda d:d.append(d[2].copy()));self.assertEqual(v["parents"][1]["duplicate_ordinals"],[1])
        v=changed(slug,0,lambda d:d[1].update(parent_admin=""));self.assertEqual(v["parents"][1]["required_count"],2);self.assertEqual(v["parents"][1]["matched_ordinals"],0)
        v=changed(slug,0,lambda d:d[1].update(required_part_count="51"));self.assertIsNone(v["parents"][1]["required_count"])
        v=changed(slug,1,lambda d:d[2].update(observed_at="2027-01-01T08:59:59+00:00"));self.assertEqual(v["parents"][1]["matched_ordinals"],1)
    def test_crosswalk(self):
        slug="archive-finding-aid-folder-version-crosswalk"
        # Correct final location with wrong prior link is baseline held; correcting only prior box passes.
        v=changed(slug,2,lambda d:d[0].update(old_box="BOX1"));self.assertEqual(v["folders"][0]["status"],"recorded_moved");self.assertEqual(v["moved"],2)
        v=changed(slug,2,lambda d:d[1].update(old_version="v9"));self.assertEqual(v["folders"][2]["status"],"hold_move_link_mismatch")
        v=changed(slug,2,lambda d:d.pop(1));self.assertEqual(v["folders"][2]["status"],"missing_move")
        v=changed(slug,1,lambda d:d[2].update(version="v9"));self.assertEqual(v["folders"][2]["status"],"hold_current_mismatch")
        v=changed(slug,2,lambda d:d.append({**d[0],"folder":"F2","move_id":"M9","evidence":"m9"}));self.assertEqual(v["folders"][1]["status"],"hold_unexpected_move")
        v=changed(slug,0,lambda d:d[2].update(folder_admin=""));self.assertEqual(v["required"],6);self.assertEqual(v["moved"],0)
        v=changed(slug,1,lambda d:d[2].update(box="BOX3",slot="2"));self.assertEqual(v["folders"][1]["status"],"hold_duplicate_observed_slot")
        v=changed(slug,0,lambda d:d[2].update(old_version="v2"));self.assertEqual(v["folders"][2]["status"],"hold_invalid")
        v=changed(slug,2,lambda d:d[1].update(observed_at="2027-01-01T08:59:59+00:00"));self.assertEqual(v["moved"],0)
    def test_lineage(self):
        slug="genealogy-source-root-lineage-audit"
        v=changed(slug,2,lambda d:d[1].update(root_alias="ROOT2"));self.assertEqual(v["questions"][0]["distinct_covered_roots"],2);self.assertEqual(v["questions"][0]["status"],"documented_root_minimum")
        v=changed(slug,2,lambda d:d[0].update(lineage_evidence=""));self.assertEqual(v["questions"][0]["documented_citations"],1);self.assertEqual(v["questions"][0]["distinct_covered_roots"],1)
        v=changed(slug,2,lambda d:d[2].update(locator="LOC-X"));self.assertEqual(v["questions"][1]["citations"][0]["status"],"hold_root_locator_mismatch")
        v=changed(slug,2,lambda d:d.append(d[0].copy()));self.assertEqual(v["questions"][0]["documented_citations"],1)
        v=changed(slug,2,lambda d:d[1].update(root_alias="ROOT-X"));self.assertEqual(v["questions"][0]["status"],"hold_invalid_records")
        v=changed(slug,1,lambda d:d[0].update(root_admin=""));self.assertEqual(v["questions"][0]["required_distinct_roots"],2);self.assertEqual(v["questions"][0]["distinct_covered_roots"],0)
        v=changed(slug,2,lambda d:d[1].update(lineage_evidence="LIN1"));self.assertEqual(v["questions"][0]["documented_citations"],0)
        v=changed(slug,0,lambda d:d[0].update(minimum_distinct_roots="51"));self.assertIsNone(v["questions"][0]["required_distinct_roots"])
        v=changed(slug,2,lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00"));self.assertEqual(v["questions"][0]["documented_citations"],1)
    def test_window(self):
        slug="genealogy-search-window-union-coverage"
        v=changed(slug,1,lambda d:d[2].update(outcome="NO_RESULT"));self.assertEqual(v["windows"][0]["covered_union"],5);self.assertEqual(v["windows"][0]["overlap_completed_years"],1);self.assertEqual(v["windows"][0]["status"],"documented_window")
        v=changed(slug,1,lambda d:d[0].update(searched_end="1801"));self.assertEqual(v["windows"][0]["covered_union"],4);self.assertEqual(v["windows"][0]["overlap_completed_years"],0)
        v=changed(slug,1,lambda d:d[0].update(outcome="INACCESSIBLE"));self.assertEqual(v["windows"][0]["inaccessible_only"],3);self.assertEqual(v["windows"][0]["covered_union"],2)
        v=changed(slug,1,lambda d:d.append(d[0].copy()));self.assertEqual(v["windows"][0]["covered_union"],2)
        v=changed(slug,1,lambda d:d[0].update(query_variant="VAR-X"));self.assertEqual(next(x for x in v["windows"] if x["query_variant"]=="VAR1" and x["question"]=="Q1")["covered_union"],2);self.assertEqual(next(x for x in v["windows"] if x["query_variant"]=="VAR2")["covered_union"],5)
        v=changed(slug,1,lambda d:d[0].update(searched_start="1799"));self.assertEqual(v["windows"][0]["covered_union"],2)
        v=changed(slug,0,lambda d:d[0].update(window_admin=""));self.assertEqual(v["windows"][0]["required_years"],5);self.assertIsNone(v["windows"][0]["covered_union"])
        v=changed(slug,0,lambda d:d[0].update(end_year="1850"));self.assertIsNone(v["windows"][0]["required_years"])
        v=changed(slug,1,lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00"));self.assertEqual(v["windows"][0]["covered_union"],2)
    def test_assertions(self):
        slug="genealogy-assertion-variant-review-evidence"
        v=changed(slug,1,lambda d:d[2].update(state="OPEN",review_receipt=""));self.assertEqual(v["fields"][0]["distinct_observed_values"],2);self.assertTrue(v["fields"][0]["conflict"]);self.assertEqual(v["fields"][0]["reviewed"],2)
        v=changed(slug,1,lambda d:d[2].update(locator="LOC-X"));self.assertEqual(v["fields"][0]["distinct_observed_values"],1);self.assertTrue(v["fields"][0]["declared_conflict"]);self.assertEqual(v["fields"][0]["status"],"hold_review_incomplete")
        v=changed(slug,1,lambda d:d[0].update(root_alias="ROOT-X"));self.assertEqual(v["fields"][0]["reviewed"],2);self.assertEqual(v["fields"][0]["distinct_observed_values"],2)
        v=changed(slug,1,lambda d:d.append(d[0].copy()));self.assertEqual(v["fields"][0]["reviewed"],2)
        v=changed(slug,1,lambda d:d[0].update(review_receipt="REC2"));self.assertEqual(v["fields"][0]["reviewed"],1)
        v=changed(slug,1,lambda d:d[0].update(value_alias="VALUE-X"));self.assertEqual(v["fields"][0]["assertions"][0]["status"],"hold_review_link_mismatch")
        v=changed(slug,0,lambda d:d[0].update(assertion_admin=""));self.assertEqual(v["fields"][0]["required"],3);self.assertEqual(v["fields"][0]["reviewed"],2)
        v=changed(slug,0,lambda d:d[0].update(assertion_id=""));self.assertEqual(v["fields"][0]["required"],2);self.assertIsNone(v["fields"][0]["review_coverage"])
        v=changed(slug,0,lambda d:d.append({k:"" for k in d[0]}));self.assertEqual(v["fields"][0]["required"],3)
        v=changed(slug,1,lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00"));self.assertEqual(v["fields"][0]["reviewed"],2)
if __name__=="__main__":unittest.main()
