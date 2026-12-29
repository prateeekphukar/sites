"""Actual stand-alone CLI subprocess regression cases; no real data."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'consignment-item-custody-state-reconcile': ('consignment_item_custody_state_reconcile', ['consignment-item-custody-state-reconcile.authority.csv', 'consignment-item-custody-state-reconcile.events.csv']), 'consignment-sale-statement-line-coverage': ('consignment_sale_statement_line_coverage', ['consignment-sale-statement-line-coverage.statements.csv', 'consignment-sale-statement-line-coverage.expected.csv', 'consignment-sale-statement-line-coverage.lines.csv']), 'sewing-fabric-piece-reservation-check': ('sewing_fabric_piece_reservation_check', ['sewing-fabric-piece-reservation-check.pieces.csv', 'sewing-fabric-piece-reservation-check.reservations.csv']), 'sewing-pattern-piece-cut-count-reconcile': ('sewing_pattern_piece_cut_count_reconcile', ['sewing-pattern-piece-cut-count-reconcile.required.csv', 'sewing-pattern-piece-cut-count-reconcile.counts.csv']), 'vehicle-trip-odometer-coverage-audit': ('vehicle_trip_odometer_coverage_audit', ['vehicle-trip-odometer-coverage-audit.windows.csv', 'vehicle-trip-odometer-coverage-audit.trips.csv']), 'vehicle-full-fill-interval-fuel-evidence': ('vehicle_full_fill_interval_fuel_evidence', ['vehicle-full-fill-interval-fuel-evidence.intervals.csv', 'vehicle-full-fill-interval-fuel-evidence.fills.csv'])}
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
    def test_custody(self):
        slug="consignment-item-custody-state-reconcile"
        for fn in [lambda d:d[1].update(from_venue="V2"),lambda d:d.append(d[1].copy()),lambda d:d[1].update(version="v9"),lambda d:d[1].update(occurred_at=d[0]["occurred_at"]),lambda d:d[2].update(to_state="held")]:
            v=changed(slug,1,fn);self.assertIsNone(v["items"][0]["recorded_state"])
        v=changed(slug,0,lambda d:d[0].update(authority_id=""));self.assertIsNone(v["items"][0]["recorded_state"])
    def test_sale(self):
        slug="consignment-sale-statement-line-coverage"
        for fn in [lambda d:d[0].update(currency="EUR"),lambda d:d[0].update(period="PER9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(amount_minor="")]:
            v=changed(slug,2,fn);self.assertEqual(v["statements"][0]["matched"],0);self.assertEqual(v["statements"][0]["required"],3)
        v=changed(slug,1,lambda d:d[0].update(expectation_admin=""));self.assertEqual(v["statements"][0]["required"],3);self.assertEqual(v["statements"][0]["matched"],0)
        v=changed(slug,1,lambda d:d[0].update(sale_key=""));self.assertEqual(v["statements"][0]["required"],2);self.assertIsNone(v["statements"][0]["coverage"])
    def test_fabric(self):
        slug="sewing-fabric-piece-reservation-check"
        for fn in [lambda d:d[0].update(unit="mm"),lambda d:d[0].update(reserved_length="0"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(reserved_length="90"),lambda d:d[0].update(required_width="51")]:
            v=changed(slug,1,fn);self.assertIsNone(v["pieces"][0]["remaining_length"])
        v=changed(slug,0,lambda d:d[2].update(length=""));self.assertIsNone(v["pieces"][2]["remaining_length"])
    def test_cut_count(self):
        slug="sewing-pattern-piece-cut-count-reconcile"
        for fn in [lambda d:d[0].update(version="v9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(observed_count="")]:
            v=changed(slug,1,fn);self.assertEqual(v["matched_keys"],1);self.assertEqual(v["required_keys"],4)
        v=changed(slug,0,lambda d:d[0].update(requirement_admin=""));self.assertEqual(v["required_keys"],4);self.assertEqual(v["matched_keys"],1)
        v=changed(slug,0,lambda d:d[0].update(piece=""));self.assertEqual(v["required_keys"],3);self.assertIsNone(v["coverage"])
        v=changed(slug,0,lambda d:d.append({k:"" for k in d[0]}));self.assertEqual(v["required_keys"],4)
    def test_odometer(self):
        slug="vehicle-trip-odometer-coverage-audit"
        for fn,want in [(lambda d:d[0].update(end="100"),"hold_zero_trip"),(lambda d:d[0].update(start="99"),"hold_outside_trip"),(lambda d:d.append(d[0].copy()),"hold_duplicate_trip_evidence"),(lambda d:d[0].update(distance_unit="mi"),"hold_version_unit_or_cutoff"),(lambda d:d[0].update(end="99"),"hold_reversed_trip")]:
            v=changed(slug,1,fn);self.assertIsNone(v["intervals"][0]["covered_union"]);self.assertEqual(v["intervals"][0]["status"],want)
        v=changed(slug,1,lambda d:d[1].update(start="101",end="102"));self.assertEqual(v["intervals"][0]["covered_union"],6);self.assertEqual(v["intervals"][0]["overlaps"][0]["distance"],1)
    def test_fuel(self):
        slug="vehicle-full-fill-interval-fuel-evidence"
        for fn in [lambda d:d[1].update(volume="0"),lambda d:d[1].update(volume_unit="gal"),lambda d:d.append(d[1].copy()),lambda d:d.pop(2),lambda d:d[1].update(kind="closing_full")]:
            v=changed(slug,1,fn);self.assertIsNone(v["intervals"][0]["distance_per_volume"])
        v=changed(slug,1,lambda d:d[0].update(volume="999"));self.assertEqual(v["intervals"][0]["closing_plus_partials"],"20.000000")
        v=changed(slug,0,lambda d:d[0].update(complete_log="no"));self.assertIsNone(v["intervals"][0]["distance_per_volume"])
        v=changed(slug,0,lambda d:d.append({**d[0],"interval":"INT2","interval_admin":"A99","evidence":"a99","opening_odo":"200","closing_odo":"350","opening_at":"2027-01-01T10:00:00+00:00","closing_at":"2027-01-01T12:00:00+00:00"}))
        self.assertEqual([x["status"] for x in v["intervals"][:2]],["hold_overlapping_or_touching_intervals"]*2)
        v=changed(slug,0,lambda d:d.append({**d[0],"interval":"INT2","interval_admin":"A99","evidence":"a99","opening_odo":"300","closing_odo":"350","opening_at":"2027-01-01T11:00:00+00:00","closing_at":"2027-01-01T12:00:00+00:00"}))
        self.assertEqual([x["status"] for x in v["intervals"][:2]],["hold_overlapping_or_touching_intervals"]*2)
        v=changed(slug,1,lambda d:d[3].update(evidence=d[0]["evidence"]))
        self.assertIsNone(v["intervals"][0]["distance_per_volume"])
        self.assertIsNone(v["intervals"][1]["distance_per_volume"])
if __name__=="__main__":unittest.main()
