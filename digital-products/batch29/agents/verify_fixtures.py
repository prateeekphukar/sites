"""Independent local synthetic fixture oracle. No actual student data or model."""
from pathlib import Path
from fractions import Fraction
import json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
base=Path(__file__).resolve().parent;root=base.parent;checked=0
for p in sorted(base.glob("*/fixtures.json")):
    pack=p.parent;data=json.loads(p.read_text())
    for side in ("input","output"):
        schema=json.loads((pack/(side+".schema.json")).read_text())
        Draft202012Validator.check_schema(schema);v=Draft202012Validator(schema,format_checker=FormatChecker())
        v.validate(data["valid_example"]["input" if side=="input" else "expected_output"]);checked+=1
        for bad in data["invalid_"+side+"_examples"]:
            assert not v.is_valid(bad[side]),(pack.name,bad["name"]);checked+=1
    x=data["valid_example"]["input"];y=data["valid_example"]["expected_output"];rr=y["results"];r=rr[0]
    if pack.name.startswith("academic-drop"):
        kept=x["assessed_records"]; drop=min([z for z in kept if not z["protected"]],key=lambda z:(Fraction(z["earned"],z["maximum"]),z["priority"]))
        assert drop["record_id"]==r["selected_drop"]=="REC-B"
        assert min(kept,key=lambda z:z["earned"])["record_id"]!="REC-B"
        assert sum(z["earned"] for z in kept)-drop["earned"]==r["retained_earned"]==3
        assert sum(z["maximum"] for z in kept)-drop["maximum"]==r["retained_possible"]==5
    elif pack.name.startswith("academic-remaining"):
        for s,o in zip(x["scenario_records"],rr):
            denominator=s["current_possible"]+s["remaining_max"]
            needed=(s["target_bps"]*denominator+9999)//10000
            remaining=max(0,needed-s["current_earned"])
            assert (denominator,needed,remaining)==(o["final_possible"],o["threshold_earned"],o["minimum_required_remaining"])
        assert [o["minimum_required_remaining"] for o in rr]==[23,20,0]
    elif pack.name.startswith("academic-attempt"):
        graded=[z for z in x["attempts"] if z["state"]=="GRADED"]
        highest=max(graded,key=lambda z:(Fraction(z["earned"],z["maximum"]),z["sequence"]))
        latest=max(graded,key=lambda z:z["sequence"])
        assert highest["attempt_id"]==r["selected_attempt"]=="ATT-A" and latest["attempt_id"]=="ATT-B"
        assert min(x["cap_bps"],10000*highest["earned"]//highest["maximum"])==r["capped_bps"]==7500
        assert min(x["cap_bps"],10000*latest["earned"]//latest["maximum"])==7000
        assert r["recorded_attempt"]!=r["selected_attempt"] and r["difference_bps"]==0
    elif pack.name.startswith("academic-status"):
        by={z["assessment"]:z["maximum"] for z in x["assessments"]}
        def calc(obs):
            current=[o for o in obs if o["state"] in ("GRADED","MISSING_ZERO")]
            a=sum(o["earned"] for o in current);b=sum(by[o["assessment"]] for o in current)
            pending=sum(by[o["assessment"]] for o in obs if o["state"]=="NOT_GRADED")
            return a,b,pending,a,a+pending,b+pending
        obs=x["status_records"]
        assert calc(obs)==(8,20,10,8,18,30)
        obs=[dict(o) for o in obs];obs[1]["state"]="EXCUSED";obs[1]["earned"]=None
        assert calc(obs)==(8,10,10,8,18,20)
    elif pack.name.startswith("academic-explicit"):
        for s,o in zip(x["grade_records"],rr):
            delay=max(0,s["submitted"]-s["due"]-s["grace"])
            n=(delay+s["step_length"]-1)//s["step_length"]
            nominal=n*s["points_per_step"]
            adjusted=min(s["original_earned"],max(s["protective_floor"],s["original_earned"]-nominal))
            assert (delay,n,nominal,adjusted)==(o["post_grace_delay"],o["step_count"],o["nominal_deduction"],o["adjusted_points"])
        assert [o["adjusted_points"] for o in rr]==[6,8,3]
    elif pack.name.startswith("academic-repeat"):
        by={z["attempt_id"]:z["credits"] for z in x["attempts"]};obs=x["inclusion_records"]
        def calc(inc):
            quality=[z for z in inc if z["include_quality"]=="YES"]
            raw=sum(by.values());num=sum(by[z["attempt_id"]]*z["quality_points_per_credit"] for z in quality)
            den=sum(by[z["attempt_id"]] for z in quality)
            claim=sum(by[z["attempt_id"]] for z in inc if z["earned_credit"]=="YES")
            return raw,num,den,claim
        assert calc(obs)==(6,18,6,6)
        assert r["earned_excess"]==3 and r["verified_earned_credits"] is None
        obs=[dict(o) for o in obs];obs[1]["earned_credit"]="NO";assert calc(obs)==(6,18,6,3)
    else:raise AssertionError(pack.name)
    ET.parse(pack/"workflow.svg");print(pack.name,"schema + independent fixture PASS")
links=0
for vault in (root/"obsidian-vaults").glob("*-room"):
    ET.parse(vault/"Assets/workflow.svg")
    for note in vault.rglob("*.md"):
        for target in re.findall(r"\[\[([^\]|]+)",note.read_text()):
            q=vault/target
            if not q.suffix:q=q.with_suffix(".md")
            assert q.is_file(),(note,target);links+=1
print(f"{checked} schema assertions; six independent fixture calculations; {links} wiki links; nine SVG XML parses PASS")
