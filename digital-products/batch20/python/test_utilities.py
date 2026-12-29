"""Actual stand-alone CLI subprocess regression cases; no real data."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'workout-planned-set-record-coverage': ('workout_planned_set_record_coverage', ['workout-planned-set-record-coverage.required.csv', 'workout-planned-set-record-coverage.observations.csv']), 'workout-external-load-volume-reconcile': ('workout_external_load_volume_reconcile', ['workout-external-load-volume-reconcile.totals.csv', 'workout-external-load-volume-reconcile.required.csv', 'workout-external-load-volume-reconcile.observations.csv']), 'travel-booking-revision-field-reconcile': ('travel_booking_revision_field_reconcile', ['travel-booking-revision-field-reconcile.required.csv', 'travel-booking-revision-field-reconcile.observations.csv']), 'travel-accommodation-night-coverage-audit': ('travel_accommodation_night_coverage_audit', ['travel-accommodation-night-coverage-audit.windows.csv', 'travel-accommodation-night-coverage-audit.bookings.csv', 'travel-accommodation-night-coverage-audit.observations.csv']), 'wardrobe-outfit-item-availability-audit': ('wardrobe_outfit_item_availability_audit', ['wardrobe-outfit-item-availability-audit.required.csv', 'wardrobe-outfit-item-availability-audit.observations.csv']), 'wardrobe-item-wear-day-count-reconcile': ('wardrobe_item_wear_day_count_reconcile', ['wardrobe-item-wear-day-count-reconcile.intervals.csv', 'wardrobe-item-wear-day-count-reconcile.events.csv'])}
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
    def test_sets(self):
        slug="workout-planned-set-record-coverage"
        for fn in [lambda d:d[0].update(reps=""),lambda d:d[0].update(revision="v9"),lambda d:d.append(d[0].copy()),lambda d:d[1].update(reps="1"),lambda d:d[0].update(state="unknown")]:
            v=changed(slug,1,fn);self.assertEqual(v["recorded"],1);self.assertEqual(v["required"],3)
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["required"],3);self.assertEqual(v["recorded"],1)
        v=changed(slug,0,lambda d:d[0].update(set_key=""));self.assertEqual(v["required"],2);self.assertIsNone(v["coverage"])
    def test_load(self):
        slug="workout-external-load-volume-reconcile"
        for fn in [lambda d:d[0].update(load=""),lambda d:d[0].update(mass_unit="lb"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(reps="1.5"),lambda d:d[0].update(revision="v9")]:
            v=changed(slug,2,fn);self.assertIsNone(v["contexts"][0]["calculated_total"])
        v=changed(slug,2,lambda d:d[0].update(load="0"));self.assertEqual(v["contexts"][0]["calculated_total"],"0.000000");self.assertEqual(v["contexts"][0]["difference"],"-15.000000")
        v=changed(slug,1,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["contexts"][0]["required"],2);self.assertEqual(v["contexts"][0]["recorded"],1)
    def test_booking(self):
        slug="travel-booking-revision-field-reconcile"
        for fn in [lambda d:d[0].update(start="2027-02-01T04:30:00"),lambda d:d[0].update(revision="v9"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(observed_at="2027-01-01T08:59:59+00:00"),lambda d:d[1].update(observed_state="confirmed")]:
            v=changed(slug,1,fn);self.assertEqual(v["matched"],1);self.assertEqual(v["required"],3)
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["required"],3);self.assertEqual(v["matched"],1)
        v=changed(slug,0,lambda d:d[0].update(booking_key=""));self.assertEqual(v["required"],2);self.assertIsNone(v["coverage"])
        v=changed(slug,0,lambda d:d[2].update(baseline_admin="B3"));self.assertEqual(v["matched"],3);self.assertEqual(v["bookings"][2]["matched_state"],"cancelled")
    def test_lodging(self):
        slug="travel-accommodation-night-coverage-audit"
        for fn in [lambda d:d[0].update(reference_alias="RX"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(revision="v9"),lambda d:d[0].update(state="pending")]:
            v=changed(slug,2,fn);self.assertEqual(v["trips"][0]["confirmed_union_nights"],3)
        v=changed(slug,1,lambda d:d[0].update(start_date="2027-01-31"));self.assertEqual(v["trips"][0]["lodgings"][0]["status"],"hold_outside_window")
        v=changed(slug,1,lambda d:d[0].update(end_date="2027-02-01"));self.assertEqual(v["trips"][0]["lodgings"][0]["status"],"hold_nonpositive_or_reversed")
    def test_outfit(self):
        slug="wardrobe-outfit-item-availability-audit"
        for fn in [lambda d:d[0].update(asset_revision="a9"),lambda d:d[0].update(availability_date="2026-12-30"),lambda d:d.append(d[0].copy()),lambda d:d[0].update(state="unknown")]:
            v=changed(slug,1,fn);self.assertEqual(v["available"],0);self.assertEqual(v["required"],3)
        v=changed(slug,0,lambda d:d[0].update(baseline_admin=""));self.assertEqual(v["required"],3);self.assertEqual(v["available"],0)
        v=changed(slug,0,lambda d:d[0].update(item=""));self.assertEqual(v["required"],2);self.assertIsNone(v["availability_coverage"])
        v=changed(slug,1,lambda d:d.append({**d[0],"outfit":"OUT2","state":"laundry","observation_id":"O99","evidence":"o99"}));self.assertEqual(v["available"],0);self.assertEqual(v["items"][0]["status"],"hold_conflicting_item_state")
    def test_wear(self):
        slug="wardrobe-item-wear-day-count-reconcile"
        for fn in [lambda d:d[0].update(wear_date="2026-11-30"),lambda d:d[0].update(wear_date=d[1]["wear_date"]),lambda d:d.append(d[0].copy()),lambda d:d[0].update(revision="v9")]:
            v=changed(slug,1,fn);self.assertIsNone(v["items"][0]["calculated_closing"])
        v=changed(slug,0,lambda d:d[1].update(zero_events_affirmed="no"));self.assertIsNone(v["items"][1]["evidenced_wear_days"])
        v=changed(slug,0,lambda d:d[0].update(closing_count="0"));self.assertEqual(v["items"][0]["difference"],6);self.assertEqual(v["items"][0]["status"],"variance")
        v=changed(slug,0,lambda d:d.append({k:"" for k in d[0]}));self.assertEqual(len(v["items"]),4)
if __name__=="__main__":unittest.main()
