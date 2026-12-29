"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'stitch-fabric-count-asymmetric-margin-fit': ('stitch_fabric_count_asymmetric_margin_fit', ['stitch-fabric-count-asymmetric-margin-fit.authorities.csv', 'stitch-fabric-count-asymmetric-margin-fit.records.csv']), 'stitch-two-project-color-deficit-rounding': ('stitch_two_project_color_deficit_rounding', ['stitch-two-project-color-deficit-rounding.authorities.csv', 'stitch-two-project-color-deficit-rounding.records.csv']), 'stitch-continuous-strand-remnant-bundle-capacity': ('stitch_continuous_strand_remnant_bundle_capacity', ['stitch-continuous-strand-remnant-bundle-capacity.authorities.csv', 'stitch-continuous-strand-remnant-bundle-capacity.records.csv']), 'stitch-chart-page-rectangular-overlap-union': ('stitch_chart_page_rectangular_overlap_union', ['stitch-chart-page-rectangular-overlap-union.authorities.csv', 'stitch-chart-page-rectangular-overlap-union.records.csv']), 'stitch-chart-center-half-cell-parity': ('stitch_chart_center_half_cell_parity', ['stitch-chart-center-half-cell-parity.authorities.csv', 'stitch-chart-center-half-cell-parity.records.csv']), 'stitch-thread-lot-single-source-capacity': ('stitch_thread_lot_single_source_capacity', ['stitch-thread-lot-single-source-capacity.authorities.csv', 'stitch-thread-lot-single-source-capacity.records.csv'])}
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
    def test_fit(self):
        s="stitch-fabric-count-asymmetric-margin-fit"
        r=changed(s,1,lambda d:d[0].update(piece_w="232",piece_h="149"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["width_surplus_mm"],r["result"]["height_surplus_mm"]),("aligned",0,0))
        r=changed(s,1,lambda d:d[0].update(over="1"))["scopes"][0]
        self.assertEqual((r["result"]["required_w_mm"],r["result"]["required_h_mm"]),(141,95))
        r=changed(s,1,lambda d:d[0].update(left="0",right="0",top="0",bottom="0"))["scopes"][0]
        self.assertEqual((r["result"]["required_w_mm"],r["result"]["required_h_mm"]),(182,109))
        for mutation in [lambda d:d[0].update(count="0"),lambda d:d[0].update(over="3"),lambda d:d[0].update(left="-1"),lambda d:d[0].update(piece_w="0"),lambda d:d[0].update(stitches_h="1001")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_colors(self):
        s="stitch-two-project-color-deficit-rounding"
        r=changed(s,1,lambda d:d[0].update(unreserved_stock="120"))["scopes"][0]["result"]
        self.assertEqual((r["total_packs"],r["colors"][0]["deficit_mm"]),(1,0))
        r=changed(s,1,lambda d:d[0].update(pack_capacity="10"))["scopes"][0]["result"]
        self.assertEqual((r["total_packs"],r["pooled_lower_bound"]),(3,None))
        r=changed(s,1,lambda d:d[0].update(need_one="0",need_two="0",unreserved_stock="0"))["scopes"][0]["result"]
        self.assertEqual(r["colors"][0]["packs"],0)
        for mutation in [lambda d:d[1].update(color="C1"),lambda d:d[0].update(project_one="P2"),lambda d:d[0].update(unit="cm"),lambda d:d[0].update(pack_capacity="0"),lambda d:d[0].update(unreserved_stock="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        self.assertIsNone(changed(s,0,lambda d:d[0].update(project_two="P1"))["scopes"][0]["result"])
    def test_remnants(self):
        s="stitch-continuous-strand-remnant-bundle-capacity"
        r=changed(s,1,lambda d:(d[0].update(length_mm="120"),d[1].update(length_mm="0"),d[2].update(length_mm="0")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["bundle_capacity"]),("aligned",1))
        r=changed(s,1,lambda d:d[0].update(length_mm="65"))["scopes"][0]["result"]
        self.assertEqual((r["loose_segments"],r["pieces"][0]["leftover_mm"]),(1,5))
        r=changed(s,0,lambda d:d[0].update(requested_bundles="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(color="C2"),lambda d:d[0].update(unit="cm"),lambda d:d[0].update(length_mm=""),lambda d:d[0].update(length_mm="1000001")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        for mutation in [lambda d:d[0].update(strand_mm="0"),lambda d:d[0].update(bundle_size="7")]:
            self.assertIsNone(changed(s,0,mutation)["scopes"][0]["result"])
    def test_union(self):
        s="stitch-chart-page-rectangular-overlap-union"
        r=changed(s,1,lambda d:d[1].update(y1="2"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["union_area"],r["result"]["uncovered_area"]),("held",36,4))
        r=changed(s,0,lambda d:d[0].update(claimed_union="39"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["full_coverage"],r["result"]["claim_matches"]),("held",True,False))
        r=changed(s,1,lambda d:(d[0].update(x2="5"),d[1].update(x1="6")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["overlap_area"]),("aligned",0))
        r=changed(s,1,lambda d:d[1].update(x1="6"))["scopes"][0]
        self.assertEqual(r["result"]["overlap_area"],4)
        for mutation in [lambda d:d[1].update(x1="11"),lambda d:d[1].update(x2="4"),lambda d:d[1].update(y1="0"),lambda d:d[1].update(y2="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_center(self):
        s="stitch-chart-center-half-cell-parity"
        r=changed(s,1,lambda d:d[0].update(x2="4"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["offset_x2"],r["result"]["observed_x_kind"]),("held",-1,"boundary"))
        r=changed(s,1,lambda d:d[0].update(x2="0",y2="8"))["scopes"][0]
        self.assertEqual((r["result"]["offset_x2"],r["result"]["offset_y2"]),(-5,4))
        r=changed(s,1,lambda d:d[0].update(chart_w="4",chart_h="5",x2="4",y2="5"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["expected_x_kind"],r["result"]["expected_y_kind"]),("aligned","boundary","mid_cell"))
        for mutation in [lambda d:d[0].update(chart_w="0"),lambda d:d[0].update(x2="11"),lambda d:d[0].update(y2=""),lambda d:d[0].update(x2="2.5")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_lots(self):
        s="stitch-thread-lot-single-source-capacity"
        r=changed(s,0,lambda d:d[0].update(same_lot_required="NO"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["applicable_sufficient"]),("aligned",True))
        r=changed(s,1,lambda d:d[0].update(unreserved_mm="80"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["lots"][0]["individual_candidate"]),("aligned",True))
        r=changed(s,1,lambda d:(d[0].update(unreserved_mm="0"),d[1].update(unreserved_mm="0")))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["combined_mm"]),("held",0))
        for mutation in [lambda d:d[1].update(lot="L1"),lambda d:d[1].update(unit="cm"),lambda d:d[1].update(color="C2"),lambda d:d[1].update(unreserved_mm="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
        for mutation in [lambda d:d[0].update(need_mm="0"),lambda d:d[0].update(same_lot_required="yes")]:
            self.assertIsNone(changed(s,0,mutation)["scopes"][0]["result"])
    def test_inventory(self):
        for s in SPECS:
            for mutation in [lambda d:d[0].update(admin=""),lambda d:d[0].update(complete="no"),lambda d:d[0].update(expected="0")]:
                self.assertEqual(changed(s,0,mutation)["scopes"][0]["status"],"held")
            r=changed(s,1,lambda d:d[0].update(scope=""))
            self.assertFalse(r["summary"]["all_aligned"])
            self.assertTrue(any(x["scope"]=="" and x["status"]=="held" for x in r["scopes"]))
            self.assertEqual(changed(s,1,lambda d:d.append({k:"" for k in d[0]})),json.loads((ROOT/"samples"/(s+".expected.json")).read_text()))
if __name__=="__main__":unittest.main()
