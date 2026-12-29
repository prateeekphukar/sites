"""Synthetic tests for five procurement/admin tools."""
import csv
from datetime import date
from pathlib import Path
import unittest

import po_receipt_reconcile as po
import supplier_performance_report as supplier
import retention_review_queue as retention
import rota_gap_audit as rota
import parcel_limit_checker as parcel

SAMPLES=Path(__file__).resolve().parent/"samples"

def read_sample(name):
    with (SAMPLES/name).open(newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))


class PurchaseOrder(unittest.TestCase):
    def test_examples(self):
        result=po.reconcile(read_sample("purchase-orders.csv"),read_sample("receipts.csv"))
        self.assertEqual((result["short_lines"],result["over_lines"],result["matched_lines"],result["exception_receipt_count"]),(1,1,1,2))
        self.assertEqual(result["po_lines"][1]["outstanding_units"],2)
        self.assertEqual(result["po_lines"][2]["surplus_units"],1)
        self.assertEqual([x["reason"] for x in result["unmatched_receipts"]],["UNKNOWN_PO_LINE","SKU_MISMATCH"])

    def test_partial_receipts_sum(self):
        result=po.reconcile(read_sample("purchase-orders.csv"),read_sample("receipts.csv")[:2])
        self.assertEqual(result["po_lines"][0]["matched_received_units"],12)

    def test_duplicate_receipt_rejected(self):
        receipts=read_sample("receipts.csv")[:1]
        with self.assertRaises(ValueError):
            po.reconcile(read_sample("purchase-orders.csv"),receipts+receipts)

    def test_positive_integer_quantities(self):
        for value in ("0","-1","1.5","1e3","NaN",""):
            with self.subTest(value=value),self.assertRaises(ValueError):
                po.units(value)


class Supplier(unittest.TestCase):
    def test_examples(self):
        a,b=supplier.report(read_sample("supplier-shipments.csv"))["suppliers"]
        self.assertEqual((a["on_time_pct"],a["acceptance_pct"],a["mean_lead_days"]),("50.00","90.00","5.00"))
        self.assertEqual(a["total_late_days"],2)
        self.assertEqual(b["on_time_pct"],"100.00")
        self.assertTrue(b["small_sample_warning"])

    def test_impossible_rejections(self):
        rows=read_sample("supplier-shipments.csv")
        rows[0]["rejected_units"]="11"
        with self.assertRaises(ValueError):
            supplier.report(rows)

    def test_impossible_date(self):
        rows=read_sample("supplier-shipments.csv")
        rows[0]["actual_date"]="2026-12-31"
        with self.assertRaises(ValueError):
            supplier.report(rows)

    def test_duplicate_shipment(self):
        rows=read_sample("supplier-shipments.csv")
        with self.assertRaises(ValueError):
            supplier.report(rows+rows[:1])

    def test_zero_denominator_percentage(self):
        self.assertIsNone(supplier.percentage(0,0))


class Retention(unittest.TestCase):
    def test_examples(self):
        result=retention.queue(read_sample("retention-records.csv"),date(2027,1,1),30)
        self.assertEqual(result["counts"],{"HOLD_REVIEW":1,"VERIFY_HOLD":1,"REVIEW_DUE":2,"UPCOMING":0,"LATER":1})
        self.assertEqual(result["records"][0]["status"],"HOLD_REVIEW")

    def test_boundary_today(self):
        row={"record_id":"SYN","category":"project","reference_date":"2027-01-01","review_after_days":"0","hold":"no"}
        self.assertEqual(retention.queue([row],date(2027,1,1))["records"][0]["status"],"REVIEW_DUE")

    def test_upcoming_boundary(self):
        row={"record_id":"SYN","category":"project","reference_date":"2027-01-01","review_after_days":"30","hold":"no"}
        self.assertEqual(retention.queue([row],date(2027,1,1))["records"][0]["status"],"UPCOMING")

    def test_unknown_hold_not_mistaken_as_no(self):
        row={"record_id":"SYN","category":"project","reference_date":"2027-01-01","review_after_days":"0","hold":"unknown"}
        self.assertEqual(retention.queue([row],date(2027,1,1))["records"][0]["status"],"VERIFY_HOLD")

    def test_future_reference_rejected(self):
        row={"record_id":"SYN","category":"project","reference_date":"2027-01-02","review_after_days":"0","hold":"no"}
        with self.assertRaises(ValueError):
            retention.queue([row],date(2027,1,1))


class Rota(unittest.TestCase):
    def test_examples(self):
        result=rota.audit(read_sample("shifts.csv"),read_sample("assignments.csv"))
        self.assertEqual([r["gap"] for r in result["shifts"]],[1,1,0])
        self.assertEqual(result["total_gap_slots"],2)
        self.assertEqual(len(result["overlap_conflicts"]),1)
        self.assertEqual(result["overlap_conflicts"][0]["shift_ids"],["SHIFT-A","SHIFT-B"])

    def test_adjacent_shifts_not_conflict(self):
        result=rota.audit(read_sample("shifts.csv")[1:], [r for r in read_sample("assignments.csv") if r["shift_id"]!="SHIFT-A"])
        self.assertEqual(result["total_gap_slots"],0)
        self.assertEqual(result["overlap_conflicts"],[])

    def test_naive_datetime_rejected(self):
        with self.assertRaises(ValueError):
            rota.instant("2027-01-01T08:00:00")

    def test_duplicate_assignment_rejected(self):
        assignments=read_sample("assignments.csv")
        with self.assertRaises(ValueError):
            rota.audit(read_sample("shifts.csv"),assignments+assignments[:1])

    def test_unknown_shift_rejected(self):
        assignments=read_sample("assignments.csv")
        assignments[0]["shift_id"]="UNKNOWN"
        with self.assertRaises(ValueError):
            rota.audit(read_sample("shifts.csv"),assignments)


class Parcel(unittest.TestCase):
    def test_examples(self):
        result=parcel.check(read_sample("parcels.csv"))
        self.assertEqual(result["exception_count"],2)
        self.assertEqual(result["packages"][0]["status"],"WITHIN_INPUT_LIMITS")
        self.assertEqual(result["packages"][1]["excess"],{"longest_side_cm":"5","weight_kg":"0.5"})
        self.assertEqual(result["packages"][2]["status"],"WITHIN_INPUT_LIMITS")
        self.assertEqual(result["packages"][3]["excess"],{"width_cm":"10","height_cm":"10"})

    def test_exact_numeric_boundary(self):
        self.assertEqual(parcel.measurement("0.1")+parcel.measurement("0.2"),parcel.measurement("0.3"))

    def test_invalid_measurement(self):
        for value in ("0","-1","NaN","Infinity","1e2","=2+2"):
            with self.subTest(value=value),self.assertRaises(ValueError):
                parcel.measurement(value)

    def test_invalid_orientation(self):
        rows=read_sample("parcels.csv")
        rows[0]["orientation"]="guess"
        with self.assertRaises(ValueError):
            parcel.check(rows)


if __name__=="__main__":
    unittest.main()
