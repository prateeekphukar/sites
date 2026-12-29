"""Synthetic tests for review and quality-control tools."""
import csv
import json
from pathlib import Path
import unittest

import scope_baseline_delta as scope
import handoff_exception_review as handoff
import support_policy_escalation as support
import client_feedback_conflict as feedback
import acceptance_retest_coverage as acceptance

SAMPLES=Path(__file__).resolve().parent/"samples"

def sample(name):
    with (SAMPLES/name).open(newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))

class Scope(unittest.TestCase):
    def test_sample_statuses(self):
        result=scope.review(sample("baseline.csv"),sample("scope-requests.csv"),"v1")
        values={r["request_id"]:r for r in result["requests"]}
        self.assertEqual(values["REQ-1"]["delta_units"],2)
        self.assertEqual(values["REQ-2"]["status"],"HOLD_STALE_BASELINE")
        self.assertEqual(values["REQ-3"]["status"],"HOLD_NEW_SCOPE")
        self.assertEqual(values["REQ-4"]["status"],"HOLD_COMPETING_REQUESTS")
        self.assertIsNone(values["REQ-5"]["delta_units"])
        self.assertEqual(values["REQ-6"]["status"],"NO_QUANTITY_CHANGE")

    def test_negative_delta(self):
        base=sample("baseline.csv")
        requests=[{"request_id":"R","deliverable_id":"DEMO-PAGES","expected_baseline_version":"v1","requested_total_units":"0"}]
        self.assertEqual(scope.review(base,requests,"v1")["requests"][0]["delta_units"],-5)

    def test_bad_quantity(self):
        for x in ("-1","1.0","NaN","1e3"):
            with self.assertRaises(ValueError):scope.quantity(x)

    def test_mixed_baselines_rejected(self):
        rows=sample("baseline.csv");rows[0]["baseline_version"]="v2"
        with self.assertRaises(ValueError):scope.review(rows,[],"v1")

class Handoff(unittest.TestCase):
    def test_sample(self):
        out=handoff.review(sample("handoff-artifacts.csv"),sample("handoff-blockers.csv"))
        a,b,c=out["artifacts"]
        self.assertEqual(a["status"],"ALL_RECORDED_BLOCKERS_HAVE_CURRENT_PASS_PROOF")
        self.assertEqual(b["status"],"HOLD_RECORDED_BLOCKERS")
        self.assertEqual([r["status"] for r in b["blockers"]],["HOLD_STALE_RETEST","HOLD_OPEN","HOLD_FAILED_RETEST","HOLD_MISSING_PROOF"])
        self.assertEqual(c["status"],"NO_RECORDED_BLOCKERS")
        self.assertEqual(out["unmatched_blockers"][0]["status"],"HOLD_UNKNOWN_ARTIFACT")

    def test_open_pass_not_release(self):
        rows=sample("handoff-blockers.csv")[:1];rows[0]["blocker_state"]="open"
        out=handoff.review(sample("handoff-artifacts.csv"),rows)
        self.assertEqual(out["artifacts"][0]["blockers"][0]["status"],"HOLD_OPEN")

    def test_no_proof_content_output(self):
        result=handoff.review(sample("handoff-artifacts.csv"),sample("handoff-blockers.csv"))
        self.assertNotIn("DEMO-PROOF-1",json.dumps(result))

    def test_bad_not_run(self):
        rows=sample("handoff-blockers.csv")[:1];rows[0]["retest_result"]="not_run"
        with self.assertRaises(ValueError):handoff.review(sample("handoff-artifacts.csv"),rows)

class Support(unittest.TestCase):
    def test_sample_routes(self):
        out=support.triage(sample("support-rules.csv"),sample("support-cases.csv"),"p2")
        self.assertEqual([r["status"] for r in out["cases"]],
                         ["PROPOSE_REVIEW","HOLD_CONTRADICTION","HOLD_NO_MATCH","HOLD_VERSION_MISMATCH","PROPOSE_ESCALATE","PROPOSE_HOLD"])
        self.assertEqual(out["cases"][1]["matched_rule_ids"],["RULE-01","RULE-02"])

    def test_ticket_identifiers_redacted(self):
        out=support.triage(sample("support-rules.csv"),sample("support-cases.csv"),"p2")
        self.assertNotIn("DEMO-PRIVATE-ID",json.dumps(out))
        self.assertEqual(out["cases"][0]["case_alias"],"CASE-0001")

    def test_duplicate_case_rejected(self):
        rows=sample("support-cases.csv")
        with self.assertRaises(ValueError):support.triage(sample("support-rules.csv"),rows+rows[:1],"p2")

    def test_multiple_agreeing_rules(self):
        rules=sample("support-rules.csv")
        rules.append({"rule_id":"RULE-05","policy_version":"p2","topic":"billing","priority":"NORMAL","action":"REVIEW"})
        self.assertEqual(support.triage(rules,sample("support-cases.csv"),"p2")["cases"][0]["status"],"PROPOSE_REVIEW")

class Feedback(unittest.TestCase):
    def test_sample(self):
        result=feedback.adjudicate(sample("review-artifacts.csv"),sample("authority-roster.csv"),sample("client-feedback.csv"))
        a,b,c,d=result["artifacts"]
        self.assertEqual(a["status"],"RECORDED_APPROVE")
        self.assertTrue(a["lower_authority_disagreement"])
        self.assertEqual(b["status"],"HOLD_EQUAL_AUTHORITY_CONFLICT")
        self.assertEqual(c["status"],"HOLD_NO_CURRENT_AUTHORIZED_DECISION")
        self.assertEqual((c["stale_authorized_records"],c["unauthorized_records"]),(1,1))
        self.assertEqual(d["status"],"RECORDED_CHANGES")

    def test_higher_authority_pending(self):
        rows=sample("client-feedback.csv")[1:2]
        result=feedback.adjudicate(sample("review-artifacts.csv"),sample("authority-roster.csv"),rows)
        self.assertEqual(result["artifacts"][0]["status"],"HOLD_HIGHER_AUTHORITY_PENDING")

    def test_missing_same_rank(self):
        rows=sample("client-feedback.csv")[2:3]
        result=feedback.adjudicate(sample("review-artifacts.csv"),sample("authority-roster.csv"),rows)
        self.assertEqual(result["artifacts"][1]["status"],"HOLD_HIGHER_AUTHORITY_PENDING")

    def test_same_reviewer_different_artifacts_allowed_and_duplicate_rejected(self):
        roster=sample("authority-roster.csv")
        feedback.adjudicate(sample("review-artifacts.csv"),roster,[])
        with self.assertRaises(ValueError):
            feedback.adjudicate(sample("review-artifacts.csv"),roster+roster[:1],[])

    def test_reviewer_names_not_exported(self):
        result=feedback.adjudicate(sample("review-artifacts.csv"),sample("authority-roster.csv"),sample("client-feedback.csv"))
        self.assertNotIn("REVIEWER-",json.dumps(result))

class Acceptance(unittest.TestCase):
    def test_sample_statuses(self):
        result=acceptance.coverage(sample("defects.csv"),sample("retests.csv"),"b2")
        statuses=[d["status"] for d in result["defects"]]
        self.assertEqual(statuses,["CURRENT_PASS_PROOF_RECORDED","HOLD_NO_CURRENT_PASS","HOLD_FAILED_CURRENT_RETEST",
                         "HOLD_FIX_STILL_OPEN","HOLD_MISSING_RETEST_PROOF","HOLD_CONFLICTING_RETESTS"])
        self.assertEqual((result["current_pass_proof_count"],result["hold_count"]),(1,5))
        self.assertEqual(result["unknown_defect_retest_ids"],["RET-8"])

    def test_current_failure_without_proof_stays_failed(self):
        rows=[{"retest_id":"X","defect_id":"DEF-1","build":"b2","result":"fail","proof_ref":""}]
        out=acceptance.coverage(sample("defects.csv"),rows,"b2")
        self.assertEqual(out["defects"][0]["status"],"HOLD_FAILED_CURRENT_RETEST")
        self.assertEqual(out["defects"][0]["missing_current_proof"],1)

    def test_duplicate_retest_rejected(self):
        r=sample("retests.csv")
        with self.assertRaises(ValueError):acceptance.coverage(sample("defects.csv"),r+r[:1],"b2")

    def test_not_run_cannot_have_proof(self):
        rows=[{"retest_id":"X","defect_id":"DEF-1","build":"b2","result":"not_run","proof_ref":"fake"}]
        with self.assertRaises(ValueError):acceptance.coverage(sample("defects.csv"),rows,"b2")

    def test_proof_body_not_exported(self):
        result=acceptance.coverage(sample("defects.csv"),sample("retests.csv"),"b2")
        self.assertNotIn("DEMO-PROOF",json.dumps(result))

if __name__=="__main__":
    unittest.main()
