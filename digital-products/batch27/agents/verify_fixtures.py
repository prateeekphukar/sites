"""Independent local schema/fixture oracle; no network/model or actual records."""
from pathlib import Path
import json, re, xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator, FormatChecker
base=Path(__file__).resolve().parent; root=base.parent; checked=0
for path in sorted(base.glob("*/fixtures.json")):
    pack=path.parent; data=json.loads(path.read_text())
    for side in ("input","output"):
        schema=json.loads((pack/(side+".schema.json")).read_text())
        Draft202012Validator.check_schema(schema)
        validator=Draft202012Validator(schema,format_checker=FormatChecker())
        validator.validate(data["valid_example"]["input" if side=="input" else "expected_output"]); checked+=1
        for invalid in data["invalid_"+side+"_examples"]:
            assert not validator.is_valid(invalid[side]),(pack.name,invalid["name"]);checked+=1
    x=data["valid_example"]["input"]; y=data["valid_example"]["expected_output"]; r=y["results"][0]
    if pack.name.startswith("freelance-session-boundary"):
        paused=set()
        for p in x["pause_records"]:
            if p["pause_id"]:paused.update(range(p["start"],p["end"]))
        before=set(range(x["start"],x["boundary"]));after=set(range(x["boundary"],x["end"]))
        assert (len(before & paused),len(after & paused))==(r["before_pause_union"],r["after_pause_union"])==(20,10)
        assert (len(before-paused),len(after-paused))==(r["calculated_before"],r["calculated_after"])==(10,20)
        obs=x["recorded_split"][0]
        assert r["calculated_total"]==obs["before_minutes"]+obs["after_minutes"]==30
        assert (r["calculated_before"]-obs["before_minutes"],r["calculated_after"]-obs["after_minutes"])==(-10,10)
    elif pack.name.startswith("freelance-overlap"):
        a,b=[set(range(s["start"],s["end"])) for s in x["sessions"]]
        assert (len(a-b),len(b-a),len(a&b),len(a|b))==(r["exclusive_a"],r["exclusive_b"],r["contested_minutes"],r["union_minutes"])==(30,30,30,90)
    elif pack.name.startswith("freelance-rounding"):
        m=[s["minutes"] for s in x["sessions"] if s["record_id"]];i=x["increment"]
        exact=sum(m); sep=sum(((v+i-1)//i)*i for v in m); pool=((exact+i-1)//i)*i
        assert (exact,sep,pool,sep-pool)==(r["exact_total"],r["per_session_ceiling"],r["pooled_ceiling"],r["level_difference"])==(14,30,15,15)
        assert pool-x["rounding_observations"][0]["recorded_minutes"]==r["comparison_difference"]==-15
    elif pack.name.startswith("freelance-rate-version"):
        session=set(range(x["start"],x["end"]))
        a,b=[session & set(range(s["start"],s["end"])) for s in x["version_windows"]]
        assert (len(a|b),len(session-(a|b)),len(a&b))==(r["covered_minutes"],r["gap_minutes"],r["overlap_minutes"])==(60,0,0)
        points=sum(len(s)*w["points_per_minute"] for s,w in zip((a,b),x["version_windows"]))
        assert points==r["calculated_total_points"]==150
        assert points-x["recorded_total"][0]["total_points"]==r["total_difference"]==-30
    elif pack.name.startswith("freelance-retainer"):
        cap=x["carry_cap"];remaining=x["usage_records"][0]["usage_minutes"];detail=[]
        for c in sorted(x["carry_cohorts"],key=lambda c:c["priority"]):
            expired=c["remainder_minutes"] if c["expiry_day"]<=x["cutoff_day"] else 0
            eligible=c["remainder_minutes"]-expired
            accepted=min(eligible,cap);cap-=accepted
            used=min(accepted,remaining);remaining-=used
            detail.append(dict(cohort=c["cohort_id"],expired=expired,eligible=eligible,cap_excluded=eligible-accepted,accepted=accepted,used=used,remaining=accepted-used))
        assert detail==y["cohort_results"]
        fresh=min(x["fresh_minutes"],remaining);remaining-=fresh
        assert (sum(c["used"] for c in detail),fresh,x["fresh_minutes"]-fresh,remaining)==(r["carry_used"],r["fresh_used"],r["fresh_remaining"],r["overage_minutes"])==(40,50,10,0)
    elif pack.name.startswith("freelance-time-export"):
        total=sum(s["minutes"] for s in x["replacement_segments"] if s["segment_id"])
        delta=total-x["original_minutes"]
        assert (total,delta,delta-x["adjustment_records"][0]["signed_minutes"])==(r["replacement_minutes"],r["expected_delta"],r["delta_difference"])==(55,-5,-60)
    else:raise AssertionError(pack.name)
    ET.parse(pack/"workflow.svg");print(pack.name,"schema + independent sample PASS")
links=0
for vault in (root/"obsidian-vaults").glob("*-room"):
    ET.parse(vault/"Assets/workflow.svg")
    for note in vault.rglob("*.md"):
        for target in re.findall(r"\[\[([^\]|]+)",note.read_text()):
            p=vault/target
            if not p.suffix:p=p.with_suffix(".md")
            assert p.is_file(),(note,target);links+=1
print(f"{checked} schema assertions; 6 independent fixture calculations; {links} wiki links; 9 SVG XML parses PASS")
