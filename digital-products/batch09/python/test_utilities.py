"""Execute actual CLI programs and compare whole results to manually enumerated fixtures."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
BASE = Path(__file__).resolve().parent
NOW = "2027-01-01T12:00Z"
CASES = {
    "move_box_arrival_manifest_reconcile": ["move-dispatch.csv","move-arrival.csv"],
    "move_item_condition_evidence_pair": ["move-condition.csv"],
    "shared_home_essentials_assignment_conflict": ["home-essentials.csv","home-commitments.csv"],
    "shared_gear_loan_capacity_check": ["gear-pools.csv","gear-loans.csv"],
    "gear_return_inspection_clearance": ["gear-checkout.csv","gear-returns.csv"],
    "utility_meter_reading_discrepancy": ["meter-readings.csv","meter-reports.csv"]
}

def cli(name,args,now=NOW):
    return subprocess.run([sys.executable,"-B",str(BASE/f"{name}.py"),*map(str,args),"--as-of",now],
                          capture_output=True,text=True)

def actual(name, inputs, now=NOW):
    r=cli(name,inputs,now)
    if r.returncode: raise AssertionError(r.stderr)
    return json.loads(r.stdout)

def tempcsv(directory,name,rows):
    p=Path(directory)/name
    with p.open("w",encoding="utf8",newline="") as f:
        csv.writer(f).writerows(rows)
    return p

class ExactFixtures(unittest.TestCase):
    def test_six_actual_cli_exact_result(self):
        for name,inputs in CASES.items():
            with self.subTest(name=name):
                files=[BASE/"samples"/i for i in inputs]
                expected=json.loads((BASE/"samples"/f"{name}.expected.json").read_text())
                self.assertEqual(actual(name,files),expected)

    def test_all_reject_naive_asof(self):
        for name,inputs in CASES.items():
            with self.subTest(name=name):
                r=cli(name,[BASE/"samples"/i for i in inputs],"2027-01-01")
                self.assertEqual(r.returncode,2)

    def test_all_reject_malformed_header(self):
        with tempfile.TemporaryDirectory() as d:
            bad=tempcsv(d,"bad.csv",[["wrong","wrong"],["a","b"]])
            for name,inputs in CASES.items():
                with self.subTest(name=name):
                    r=cli(name,[bad,*[BASE/"samples"/i for i in inputs[1:]]])
                    self.assertEqual(r.returncode,2)

    def test_box_empty_no_false_success(self):
        with tempfile.TemporaryDirectory() as d:
            dispatch=tempcsv(d,"d.csv",[["box_id","destination_room","dispatched_at"]])
            arrive=tempcsv(d,"a.csv",[["box_id","arrival_room","arrived_at"]])
            self.assertFalse(actual("move_box_arrival_manifest_reconcile",[dispatch,arrive])["all_matched"])

    def test_box_duplicate_arrival_and_future(self):
        with tempfile.TemporaryDirectory() as d:
            dispatch=tempcsv(d,"d.csv",[["box_id","destination_room","dispatched_at"],
                                       ["A","X","2027-01-01T08:00Z"],["B","X","2027-01-01T08:00Z"]])
            arrive=tempcsv(d,"a.csv",[["box_id","arrival_room","arrived_at"],
                                       ["A","X","2027-01-01T09:00Z"],["A","X","2027-01-01T09:01Z"],
                                       ["B","X","2027-01-01T13:00Z"]])
            out=actual("move_box_arrival_manifest_reconcile",[dispatch,arrive])
            self.assertEqual(out["boxes"],{"A":"hold_duplicate_or_blank","B":"hold_invalid_record"})
    
    def test_item_evidence_unknown_and_cross_item_duplicate(self):
        with tempfile.TemporaryDirectory() as d:
            e=tempcsv(d,"e.csv",[["item_id","phase","recorded_at","condition","evidence_ref"],
                                 ["IT1","before","2027-01-01T08:00Z","good","A"],
                                 ["IT2","before","2027-01-01T09:00Z","good","A"],
                                 ["IT3","before","2027-01-01T08:00Z","unknown","B"],
                                 ["IT3","after","2027-01-01T09:00Z","good","C"]])
            out=actual("move_item_condition_evidence_pair",[e])
            self.assertEqual(out["items"],{"IT1":"hold_duplicate_or_blank_reference","IT2":"hold_duplicate_or_blank_reference","IT3":"hold_invalid_record"})

    def test_home_multiple_even_same_party_and_exact_quantity(self):
        with tempfile.TemporaryDirectory() as d:
            e=tempcsv(d,"e.csv",[["item_id","scope","needed_quantity","owner"],["A","shared","2","P"]])
            c=tempcsv(d,"c.csv",[["commitment_id","item_id","party_id","quantity","state"],
                                 ["C1","A","P","1","purchased"],["C2","A","P","1","committed"]])
            out=actual("shared_home_essentials_assignment_conflict",[e,c])
            self.assertEqual(out["items"]["A"]["flags"],["multiple_active_commitments"])

    def test_gear_timezone_half_open_active_and_ended(self):
        with tempfile.TemporaryDirectory() as d:
            p=tempcsv(d,"p.csv",[["pool_id","usable_units"],["P","2"]])
            r=tempcsv(d,"l.csv",[["loan_id","pool_id","start","end","units","state"],
                ["A","P","2027-01-01T11:00Z","2027-01-01T19:00+05:30","2","confirmed"],
                ["B","P","2027-01-01T13:30Z","2027-01-01T15:00Z","2","confirmed"],
                ["C","P","2027-01-01T10:00Z","2027-01-01T12:00Z","9","confirmed"]])
            out=actual("shared_gear_loan_capacity_check",[p,r])["pools"]["P"]
            self.assertEqual(out["peak_confirmed_units"],2)
            self.assertEqual(out["excess_units"],0)
    
    def test_gear_unassigned_cannot_confirm_capacity(self):
        with tempfile.TemporaryDirectory() as d:
            p=tempcsv(d,"p.csv",[["pool_id","usable_units"],["P","2"]])
            r=tempcsv(d,"l.csv",[["loan_id","pool_id","start","end","units","state"],
                ["A","","2027-01-01T12:00Z","2027-01-01T13:00Z","1","confirmed"]])
            out=actual("shared_gear_loan_capacity_check",[p,r])
            self.assertEqual(out["unassignable_loan_ids"],["A"])
            self.assertIsNone(out["pools"]["P"]["peak_confirmed_units"])

    def test_return_extra_and_duplicate_expected_hold(self):
        with tempfile.TemporaryDirectory() as d:
            q=tempcsv(d,"q.csv",[["loan_id","component_id","expected_units"],
                ["Q1","C","1"],["Q2","C","1"],["Q2","C","1"]])
            r=tempcsv(d,"r.csv",[["return_id","loan_id","component_id","returned_units","condition","inspection","inspection_ref"],
                ["R1","Q1","C","2","intact","ready","E1"],["R2","Q2","C","1","intact","ready","E2"]])
            out=actual("gear_return_inspection_clearance",[q,r])["loans"]
            self.assertEqual(out["Q1"]["state"],"hold")
            self.assertEqual(out["Q2"]["state"],"hold")

    def test_meter_duplicate_interval_and_zero_tolerance(self):
        with tempfile.TemporaryDirectory() as d:
            rd=tempcsv(d,"rd.csv",[["reading_id","meter_id","unit","observed_at","value","quality"],
                ["A","M","L","2027-01-01T08:00Z","0","actual"],["B","M","L","2027-01-01T10:00Z","0","actual"],
                ["C","M","L","2027-01-01T12:00Z","0.1","actual"]])
            rp=tempcsv(d,"rp.csv",[["report_id","meter_id","unit","period_start","period_end","reported_usage","tolerance"],
                ["U1","M","L","2027-01-01T08:00Z","2027-01-01T10:00Z","0","0"],
                ["U2","M","L","2027-01-01T13:30+05:30","2027-01-01T15:30+05:30","0","0"],
                ["U3","M","L","2027-01-01T10:00Z","2027-01-01T12:00Z","0.10","0"]])
            out=actual("utility_meter_reading_discrepancy",[rd,rp])["reports"]
            self.assertEqual(out["U1"]["state"],"hold_duplicate_interval")
            self.assertEqual(out["U2"]["state"],"hold_duplicate_interval")
            self.assertEqual(out["U3"]["difference"],"0")
            self.assertEqual(out["U3"]["state"],"within_tolerance")

if __name__ == "__main__":
    unittest.main()
