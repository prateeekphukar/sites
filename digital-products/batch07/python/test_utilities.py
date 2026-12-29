"""Synthetic functional tests for six review utilities."""
import csv
from datetime import date
import json
from pathlib import Path
import unittest

import warranty_evidence_readiness as warranty
import pantry_use_first_review as pantry
import assignment_deadline_capacity as capacity
import assignment_submission_evidence as submission
import asset_usage_scope_review as usage
import asset_attribution_completeness as attribution

SAMPLES=Path(__file__).resolve().parent/"samples"
def sample(name):
    with (SAMPLES/name).open(newline="",encoding="utf-8") as f:return list(csv.DictReader(f))

class Warranty(unittest.TestCase):
    def test_samples(self):
        out=warranty.review(sample("warranty-items.csv"),date(2027,1,3))
        self.assertEqual([x["status"] for x in out["items"]],["RECORDED_PACKET_COMPLETE","RECORDED_DATE_REVIEW_REQUIRED","HOLD_MISSING_EVIDENCE","HOLD_INVALID_DATES"])
        self.assertEqual(out["items"][2]["missing_fields"],["purchase_proof_ref"])
    def test_dates_malformed_and_future(self):
        rows=sample("warranty-items.csv")[:1]
        rows[0]["issue_date"]="20271201"
        self.assertEqual(warranty.review(rows,date(2027,1,3))["items"][0]["date_issues"],["issue_date"])
        rows[0]["issue_date"]="2027-02-01"
        self.assertIn("issue_in_future",warranty.review(rows,date(2027,1,3))["items"][0]["date_issues"])
    def test_proof_text_not_exported(self):
        self.assertNotIn("DEMO-P-01",json.dumps(warranty.review(sample("warranty-items.csv"),date(2027,1,3))))
    def test_duplicate_id_rejected(self):
        rows=sample("warranty-items.csv")
        with self.assertRaises(ValueError):warranty.review(rows+rows[:1],date(2027,1,3))

class Pantry(unittest.TestCase):
    def test_sample_buckets(self):
        out=pantry.review(sample("pantry-items.csv"),date(2027,1,3),7)
        self.assertEqual([x["status"] for x in out["dated_items"]],["DATE_REVIEW_DUE","UPCOMING_REVIEW","LATER_REVIEW"])
        self.assertEqual((len(out["unknown"]),len(out["invalid"]),len(out["zero_quantity"])),(1,1,1))
        self.assertEqual(out["dated_items"][1]["quantity"],"1.5")
        self.assertEqual(out["dated_items"][1]["unit"],"kg")
    def test_invalid_label_separate(self):
        rows=sample("pantry-items.csv")[:1];rows[0]["label_date"]="2027-02-30"
        self.assertIn("invalid_label_date",pantry.review(rows,date(2027,1,3))["invalid"][0]["issues"])
    def test_unknown_type_with_date_is_unknown(self):
        rows=sample("pantry-items.csv")[:1];rows[0]["label_type"]="unknown"
        self.assertEqual(len(pantry.review(rows,date(2027,1,3))["unknown"]),1)
    def test_due_boundary_and_horizon(self):
        rows=sample("pantry-items.csv")[:1];rows[0]["label_date"]="2027-01-10"
        self.assertEqual(pantry.review(rows,date(2027,1,3),7)["dated_items"][0]["status"],"UPCOMING_REVIEW")
        rows[0]["label_date"]="2027-01-03"
        self.assertEqual(pantry.review(rows,date(2027,1,3),7)["dated_items"][0]["status"],"DATE_REVIEW_DUE")

class Capacity(unittest.TestCase):
    def test_sample_pool_and_hold(self):
        out=capacity.check(sample("deadline-assignments.csv"),sample("capacity-slots.csv"),capacity.instant("2027-01-03T08:00:00Z"))
        rows=out["assignments"]
        self.assertEqual(out["overlapping_slot_ids"],["SLOT-3","SLOT-4"])
        self.assertEqual(len(out["held_slots"]),3)
        self.assertEqual([r["usable_minutes_ending_by_deadline"] for r in rows],[90,90,90])
        self.assertEqual([r["gap_minutes"] for r in rows],[0,30,30])
        self.assertEqual(rows[0]["status"],"ESTIMATE_FITS")
    def test_invalid_deadline_holds_others(self):
        assignments=sample("deadline-assignments.csv");assignments[2]["deadline"]="2027-01-03T15:00:00"
        out=capacity.check(assignments,sample("capacity-slots.csv"),capacity.instant("2027-01-03T08:00:00Z"))
        self.assertEqual(len(out["held_assignments"]),1)
        self.assertTrue(all(x["status"]=="HOLD_OTHER_ASSIGNMENT_UNRESOLVED" for x in out["assignments"]))
    def test_adjacent_slots_accepted(self):
        out=capacity.check(sample("deadline-assignments.csv")[:1],sample("capacity-slots.csv")[:2],capacity.instant("2027-01-03T08:00:00Z"))
        self.assertEqual(out["overlapping_slot_ids"],[])
        self.assertEqual(out["assignments"][0]["usable_minutes_ending_by_deadline"],90)
    def test_slot_ending_after_due_not_counted(self):
        slots=[{"slot_id":"S","start":"2027-01-03T10:00:00Z","end":"2027-01-03T12:00:00Z","usable_minutes":"120"}]
        out=capacity.check(sample("deadline-assignments.csv")[:1],slots,capacity.instant("2027-01-03T08:00:00Z"))
        self.assertEqual(out["assignments"][0]["usable_minutes_ending_by_deadline"],0)
    def test_negative_or_impossible_minutes(self):
        self.assertRaises(ValueError,capacity.minutes,"-1")
        out=capacity.check(sample("deadline-assignments.csv")[:1],sample("capacity-slots.csv")[-1:],capacity.instant("2027-01-03T08:00:00Z"))
        self.assertEqual(out["held_slots"][0]["status"],"HOLD_INVALID_OR_PAST_SLOT")

class Submission(unittest.TestCase):
    def result(self,requirements=None,evidence=None,receipts=None):
        return submission.check(sample("submissions.csv"),sample("rubric-requirements.csv") if requirements is None else requirements,
                                sample("submission-evidence.csv") if evidence is None else evidence,
                                sample("submission-receipts.csv") if receipts is None else receipts)
    def test_sample_statuses(self):
        out=self.result()
        self.assertEqual([x["status"] for x in out["assignments"]],
                         ["RECORDED_EVIDENCE_AND_RECEIPT_PRESENT","HOLD_RUBRIC_OR_ATTACHMENT_GAP","RECORDED_CRITERION_EVIDENCE_RECEIPT_MISSING","HOLD_RECEIPT_CONFLICT"])
        self.assertEqual(out["assignments"][1]["criteria"][0]["stale_evidence_records"],1)
    def test_receipt_not_enough(self):
        out=self.result(evidence=[])
        self.assertEqual(out["assignments"][0]["status"],"HOLD_RUBRIC_OR_ATTACHMENT_GAP")
    def test_missing_rubric_reference(self):
        rows=sample("rubric-requirements.csv");rows[0]["rubric_ref"]=""
        self.assertEqual(self.result(requirements=rows)["assignments"][0]["criteria"][0]["status"],"HOLD_MISSING_RUBRIC_REF")
    def test_reference_values_not_emitted(self):
        text=json.dumps(self.result())
        self.assertNotIn("DEMO-REC-A",text);self.assertNotIn("DEMO-FILE-A",text)
    def test_unknown_rows_counted(self):
        rows=sample("submission-evidence.csv")+[{"assignment_id":"UNKNOWN","criterion_id":"X","evidence_version":"v1","attachment_ref":"X"}]
        self.assertEqual(self.result(evidence=rows)["unknown_evidence_rows"],1)

class Usage(unittest.TestCase):
    def test_samples(self):
        out=usage.review(sample("permissions.csv"),sample("planned-uses.csv"))
        self.assertEqual([r["status"] for r in out["usage_reviews"]],["RECORDED_PERMISSION_MATCH","HOLD_CONFLICT_OR_UNKNOWN","HOLD_NO_APPLICABLE_RECORD","HOLD_RECORDED_DENIAL","HOLD_CONFLICT_OR_UNKNOWN","HOLD_NO_APPLICABLE_RECORD"])
    def test_inclusive_explicit_window(self):
        rows=sample("planned-uses.csv")[:1];rows[0]["usage_date"]="2027-12-31"
        self.assertEqual(usage.review(sample("permissions.csv"),rows)["usage_reviews"][0]["status"],"RECORDED_PERMISSION_MATCH")
    def test_bad_window_rejected(self):
        p=sample("permissions.csv");p[0]["valid_until"]="2026-01-01"
        with self.assertRaises(ValueError):usage.review(p,sample("planned-uses.csv"))
    def test_wildcard_usage_rejected(self):
        uses=sample("planned-uses.csv");uses[0]["channel"]="*"
        with self.assertRaises(ValueError):usage.review(sample("permissions.csv"),uses)

class Attribution(unittest.TestCase):
    def test_samples(self):
        out=attribution.review(sample("attribution-sources.csv"),sample("attribution-uses.csv"))
        self.assertEqual([r["status"] for r in out["usage_reviews"]],["RECORDED_ATTRIBUTION_FIELDS_MATCH","HOLD_NO_SOURCE_VERSION_RECORD","HOLD_INCOMPLETE_SOURCE_FIELDS","HOLD_USAGE_CREDIT_MISMATCH","HOLD_MISSING_USAGE_CREDIT","HOLD_MULTIPLE_SOURCE_RECORDS"])
        self.assertEqual(out["usage_reviews"][2]["missing_source_fields"],["source_ref"])
    def test_multiple_identical_source_records_held(self):
        sources=sample("attribution-sources.csv")
        rows=sources+sources[:1]
        out=attribution.review(rows,sample("attribution-uses.csv")[:1])
        self.assertEqual(out["usage_reviews"][0]["status"],"HOLD_MULTIPLE_SOURCE_RECORDS")
    def test_credit_text_not_emitted(self):
        result=attribution.review(sample("attribution-sources.csv"),sample("attribution-uses.csv"))
        self.assertNotIn("Fictional credit",json.dumps(result))
    def test_duplicate_usage_rejected(self):
        u=sample("attribution-uses.csv")
        with self.assertRaises(ValueError):attribution.review(sample("attribution-sources.csv"),u+u[:1])
if __name__=="__main__":
    unittest.main()
