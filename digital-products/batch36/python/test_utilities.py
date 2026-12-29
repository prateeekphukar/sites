"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'sprite-grid-row-major-index-origin-audit': ('sprite_grid_row_major_index_origin_audit', ['sprite-grid-row-major-index-origin-audit.authorities.csv', 'sprite-grid-row-major-index-origin-audit.records.csv']), 'sprite-trim-pivot-source-reconstruction-audit': ('sprite_trim_pivot_source_reconstruction_audit', ['sprite-trim-pivot-source-reconstruction-audit.authorities.csv', 'sprite-trim-pivot-source-reconstruction-audit.records.csv']), 'sprite-clockwise-quarter-turn-pixel-coordinate-audit': ('sprite_clockwise_quarter_turn_pixel_coordinate_audit', ['sprite-clockwise-quarter-turn-pixel-coordinate-audit.authorities.csv', 'sprite-clockwise-quarter-turn-pixel-coordinate-audit.records.csv']), 'sprite-padded-rectangle-disjoint-bounds-audit': ('sprite_padded_rectangle_disjoint_bounds_audit', ['sprite-padded-rectangle-disjoint-bounds-audit.authorities.csv', 'sprite-padded-rectangle-disjoint-bounds-audit.records.csv']), 'sprite-nine-slice-fixed-edge-center-extent-audit': ('sprite_nine_slice_fixed_edge_center_extent_audit', ['sprite-nine-slice-fixed-edge-center-extent-audit.authorities.csv', 'sprite-nine-slice-fixed-edge-center-extent-audit.records.csv']), 'sprite-pingpong-endpoint-duration-cycle-audit': ('sprite_pingpong_endpoint_duration_cycle_audit', ['sprite-pingpong-endpoint-duration-cycle-audit.authorities.csv', 'sprite-pingpong-endpoint-duration-cycle-audit.records.csv'])}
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
    def test_grid(self):
        s="sprite-grid-row-major-index-origin-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_x="34",claimed_y="13"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["x"],r["result"]["y"]),("held",36,15))
        r=changed(s,1,lambda d:d[0].update(index="0",claimed_row="0",claimed_column="0",claimed_x="2",claimed_y="1"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[0].update(index="8",claimed_row="2",claimed_column="2",claimed_x="36",claimed_y="29"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(index="9"),lambda d:d[0].update(cell_w="0"),lambda d:d[0].update(left="70"),lambda d:d[0].update(gap_x=""),lambda d:d[0].update(unit="ms")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_pivot(self):
        s="sprite-trim-pivot-source-reconstruction-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_local_y="23"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["reconstructed_source_y"]),("held",31))
        r=changed(s,1,lambda d:d[0].update(source_x="0",source_y="0",claimed_source_x="0",claimed_source_y="0",claimed_local_x="-6",claimed_local_y="-8"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["local_inside_crop"]),("aligned",False))
        r=changed(s,1,lambda d:d[0].update(source_y="8",claimed_source_y="8",claimed_local_y="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["local_inside_crop"]),("aligned",True))
        for mutation in [lambda d:d[0].update(crop_w="27"),lambda d:d[0].update(source_y="40"),lambda d:d[0].update(claimed_source_x="32"),lambda d:d[0].update(claimed_local_x=""),lambda d:d[0].update(offset_x="-1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_rotate(self):
        s="sprite-clockwise-quarter-turn-pixel-coordinate-audit"
        r=changed(s,1,lambda d:d[0].update(claimed_abs_x="11"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["inverse_v_from_claim"]),("held",1))
        r=changed(s,1,lambda d:d[0].update(claimed_packed_w="5",claimed_packed_h="3"))["scopes"][0]
        self.assertEqual(r["status"],"held")
        r=changed(s,1,lambda d:d[0].update(u="0",v="0",claimed_abs_x="12",claimed_abs_y="20",claimed_inverse_u="0",claimed_inverse_v="0"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(u="5"),lambda d:d[0].update(v="3"),lambda d:d[0].update(width="0"),lambda d:d[0].update(origin_x="-1"),lambda d:d[0].update(claimed_inverse_u="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_rect(self):
        s="sprite-padded-rectangle-disjoint-bounds-audit"
        r=changed(s,1,lambda d:d[1].update(x="21",claimed_left="19",claimed_right="39"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["overlap_area"]),("held",16))
        r=changed(s,1,lambda d:d[0].update(x="1",claimed_left="-1",claimed_right="19"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["rectangles"][0]["inside"]),("held",False))
        r=changed(s,1,lambda d:d[1].update(claimed_right="41"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["overlap_area"]),("held",0))
        r=changed(s,0,lambda d:d[0].update(claimed_overlap_area="1"))["scopes"][0]
        self.assertEqual(r["status"],"held")
        for mutation in [lambda d:d[1].update(width="0"),lambda d:d[1].update(padding="-1"),lambda d:d[1].update(claimed_left=""),lambda d:d[1].update(unit="ms")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_slice(self):
        s="sprite-nine-slice-fixed-edge-center-extent-audit"
        r=changed(s,1,lambda d:d[0].update(target_w="12",target_h="10",claimed_target_center_w="0",claimed_target_center_h="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["target_nonnegative"]),("aligned",True))
        r=changed(s,1,lambda d:d[0].update(source_w="12",claimed_source_center_w="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["source_positive"]),("held",False))
        r=changed(s,1,lambda d:d[0].update(target_h="9",claimed_target_center_h="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["target_center_h"]),("held",-1))
        r=changed(s,1,lambda d:d[0].update(claimed_target_center_w="39"))["scopes"][0]
        self.assertEqual(r["status"],"held")
        for mutation in [lambda d:d[0].update(source_w="0"),lambda d:d[0].update(right="-1"),lambda d:d[0].update(claimed_source_center_h=""),lambda d:d[0].update(unit="ms")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_cycle(self):
        s="sprite-pingpong-endpoint-duration-cycle-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_order_two="C",claimed_order_three="B"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["cycle_duration_ms"]),("held",470))
        r=changed(s,0,lambda d:d[0].update(claimed_order_four="C"))["scopes"][0]
        self.assertEqual(r["status"],"held")
        r=changed(s,0,lambda d:d[0].update(claimed_count="6"))["scopes"][0]
        self.assertEqual(r["status"],"held")
        r=changed(s,0,lambda d:d[0].update(claimed_duration="350"))["scopes"][0]
        self.assertEqual(r["status"],"held")
        r=changed(s,1,lambda d:d.reverse())["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(frame_alias="B"),lambda d:d[0].update(position="2"),lambda d:d[0].update(duration="0"),lambda d:d[0].update(unit="px"),lambda d:d[0].update(duration="")]:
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
