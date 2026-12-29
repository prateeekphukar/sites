# Scope, handoff and decision-review utilities (batch 06)

Five separate original Python 3.10+ stdlib scripts. These tools address review-heavy workflows practiced by small agencies and service teams: change request comparisons, blocker evidence, rule-based case triage, review authority conflicts, and defect retests. They process explicitly supplied local UTF-8 CSV inputs, output deterministic JSON, and never edit a file, approve a scope or deliverable, close an issue, contact a customer, or deploy a workflow. All example IDs are fictional. Treat any real record identifiers as confidential and do not share output without review.

| Tool | Input to outcome | Primary safeguard |
|---|---|---|
| Scope delta | Approved quantity snapshot + requested totals → reviewable delta | stale, new, competing requests held |
| Handoff review | Artifact versions + blocker status + retest reference → evidence queue | open/stale/failed/missing results remain held |
| Support triage | Versioned policy rules + explicit case attributes → triage proposal | conflicting rules held; ticket IDs not emitted |
| Feedback conflict | Current artifact revisions + scoped authority rank + feedback decisions → conflict report | highest authorized reviewers must agree and cover current revision |
| Acceptance retest | Defect fix state + retest build/result/proof → retest coverage | failures, contradictions, still-open fixes and missing proof never counted as pass coverage |

## 1. Scope baseline quantity delta

```sh
python3 scope_baseline_delta.py samples/baseline.csv samples/scope-requests.csv --version v1
```

Baseline CSV: `deliverable_id,baseline_version,approved_units`. Request CSV: `request_id,deliverable_id,expected_baseline_version,requested_total_units`. Every ID is exact and unique in its appropriate file. Baseline contains exactly one named approved version (user supplied); units are whole 0–999,999,999 in the same owner-defined measure for each item. A request is the proposed TOTAL quantity, not an incremental addition. Multiple open requests for the same item are alternatives and all are held, not aggregated. A stale version or new item is held. Only one current existing-line request receives a calculated signed change; no-quantity-change does not mean no change in specifications, price, timing or other requirements. Sample REQ-1 +2 units; REQ-2 stale, REQ-3 new scope, REQ-4/5 competing, REQ-6 zero delta. **Review workflow:** 📄 Fixed baseline → 🔍 Version/identity → ➕ Single-request delta → 👤 Authorized review (outside this tool).

## 2. Handoff exception remediation review

```sh
python3 handoff_exception_review.py samples/handoff-artifacts.csv samples/handoff-blockers.csv
```

Artifact CSV: `artifact_id,artifact_version`. Blocker CSV: `blocker_id,artifact_id,observed_version,blocker_state,retest_version,retest_result,proof_ref`. Exact IDs and per-file uniqueness required. Blocker state: open or remediated. Retest result: pass, fail, not_run. Not-run rows leave version/proof empty; passed or failed retest must include its actual version. An older retest cannot support the current handoff. Open, no retest, stale retest, failed retest or missing proof hold the blocker. Only reported remediation with a pass and nonblank proof reference at the current artifact version receives CURRENT_PASS_PROOF_RECORDED. Artifacts with no blockers get NO_RECORDED_BLOCKERS, not an approval. Proof presence is not evidence quality: review underlying proof through your own approved process. Unknown-artifact blockers are separately flagged. Sample ART-A has current proof, ART-B held for four blockers, ART-C no recorded blockers. **Review workflow:** 📦 Current version → 🚧 Blocker state → 🧪 Retest/proof gate → ⚠️ Human handoff review.

## 3. Versioned support policy escalation router

```sh
python3 support_policy_escalation.py samples/support-rules.csv samples/support-cases.csv --version p2
```

Policy CSV: `rule_id,policy_version,topic,priority,action`. Case CSV: `ticket_ref,policy_version,topic,priority`. Topic is an owner-defined category token (letters/digits/underscore/dot/hyphen, 1–40 chars) not raw ticket text; policy rules allow `*` topic or priority. Priorities LOW/NORMAL/HIGH/URGENT, actions REVIEW/ESCALATE/HOLD. No rule precedence: **all** matching explicit rules must agree, including wildcard matches. A version mismatch, no match or conflicting actions returns a HOLD. Policy version and rule IDs must be short non-sensitive tokens. Use internal authorized rule IDs only; results expose matched rule IDs and a case ordinal, never supplied ticket identifiers or topic text. Preserve original input order to map CASE numbers locally. No ticket text classifier, automated routing or external messaging; explicit categories/urgency are provided by your team. In the sample billing+URGENT conflicts between RULE-01 and RULE-02; this case holds. **Review workflow:** 🧾 Categorized case → 🏷️ Policy version → 🧩 All matching rules → 🛑 Contradiction / proposed action.

## 4. Client feedback conflict resolver

```sh
python3 client_feedback_conflict.py samples/review-artifacts.csv samples/authority-roster.csv samples/client-feedback.csv
```

Artifacts: `artifact_id,revision`. Authority roster: `artifact_id,reviewer_id,authority_rank`. Feedback: `feedback_id,artifact_id,revision,reviewer_id,decision`. Rank 1 is highest, rank integers 1–999; roster applies to the specific artifact. Unique artifact IDs, scoped reviewer pairs and feedback IDs. Decisions: approve, changes, reject. Records from unauthorized reviewers or older revisions are counted but do not decide. For an explicit current decision all highest-ranked roster reviewers must have responded consistently. Conflicting top-rank decisions hold; missing top-rank reviewers hold rather than deferring to lower authority. A lower-rank disagreement is visible as a warning, not automatically disregarded as business advice. Reviewer IDs and raw feedback text are not returned. If all highest-ranked reviewers agree, RECORDED_APPROVE / RECORDED_CHANGES / RECORDED_REJECT describes supplied evidence only; it is not a legally binding agreement and cannot substitute for formal approval. Sample WORK-A recorded approve with lower disagreement; WORK-B holds conflicting equal-rank decisions; WORK-C no current authorized decision; WORK-D recorded changes. **Review workflow:** 🧾 Current revision → 🔐 Scoped authority → ⚖️ Equal-rank consensus → 👤 Authorized decision review.

## 5. Acceptance defect retest coverage

```sh
python3 acceptance_retest_coverage.py samples/defects.csv samples/retests.csv --build b2
```

Defects: `defect_id,fix_state`. Retests: `retest_id,defect_id,build,result,proof_ref`. Unique defect/retest IDs. Fix states open/fix_reported. Retest results pass/fail/not_run; not-run cannot have a proof reference. A current-build fail or conflict stays held; open fixes hold even after a pass, and a pass/fail missing proof remains held. Stale build retests are counted separately and do not qualify. Unknown-defect retest IDs are separately flagged. CURRENT_PASS_PROOF_RECORDED requires fix_reported plus a current-build pass with a nonempty owner-provided reference, no current failure/conflict or missing executed-test evidence. A pass/fail contradiction is never silently replaced by a later-looking row; no chronological order is inferred. Reference content is not exported or independently verified. No issue close, deployment, QA certification or client acceptance is implied. Example b2: one recorded current pass, five holds, one unknown defect. **Review workflow:** 🛠️ Defect/fix → 🏷️ Exact build → 🧪 Explicit results → ⚠️ Separate proof gaps, failures and conflicts.

## Verification

```sh
python3 -B -m unittest -v test_utilities.py
```

Synthetic tests cover exact scope deltas and unmatched versions, handoff proof and current-version conditions, wildcard contradictions, ticket identifier redaction, explicit reviewer authority including incomplete highest-rank feedback, stale or unauthorized review, current-build failures, retest conflicts and missing proof. The five shell commands above were run against included samples. No real customer data, service accounts, networking, publishing or project writes were used.
