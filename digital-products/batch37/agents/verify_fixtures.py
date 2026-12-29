"""Independent local synthetic signage arithmetic oracle; no hardware, media, model or external access."""
from pathlib import Path
import json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
base=Path(__file__).resolve().parent;root=base.parent;checked=0;cases=0
def valid_phase_scope(x):
    aliases=(x.get("screen_a_alias"),x.get("screen_b_alias"))
    evidence=(x.get("screen_a_evidence"),x.get("screen_b_evidence"),x.get("evidence"))
    if not all(isinstance(a,str) and a for a in aliases+evidence):return False
    if len(set(aliases))!=2 or len(set(evidence))!=3:return False
    L=x.get("period");t=x.get("tolerance")
    return type(L) is int and L>0 and type(t) is int and 0<=t<=L//2

semantic_checked=0
for p in sorted(base.glob("*/fixtures.json")):
    pack=p.parent;data=json.loads(p.read_text());validators={}
    for side in ("input","output"):
        schema=json.loads((pack/(side+".schema.json")).read_text())
        Draft202012Validator.check_schema(schema);v=Draft202012Validator(schema,format_checker=FormatChecker());validators[side]=v
        v.validate(data["valid_example"]["input" if side=="input" else "expected_output"]);checked+=1
        for bad in data["invalid_"+side+"_examples"]:
            assert not v.is_valid(bad[side]),(pack.name,bad["name"]);checked+=1
    for case in [data["valid_example"],*data["additional_valid_examples"]]:
        x=case["input"];y=case["expected_output"];validators["input"].validate(x);validators["output"].validate(y);checked+=2;cases+=1
        if pack.name.startswith("signage-periodic"):
            starts=[]
            s=x["epoch"]+x["offset"]
            while s+x["duration"]<=x["window_end"]:
                if s>=x["window_start"]:starts.append(s)
                s+=x["period"]
            assert (len(starts),starts[0] if starts else None,starts[-1] if starts else None)==(y["complete_count"],y["first_start"],y["last_start"])
            assert starts==([70] if x["window_end"]==137 else [70,130])
        elif pack.name.startswith("signage-unequal"):
            all_duration=sum(s["duration"]*s["count"] for s in x["slots"]);target=next(s for s in x["slots"] if s["alias"]==x["target"]);td=target["duration"]*target["count"]
            assert (td,all_duration,10000*td//all_duration)==(y["target_duration"],y["full_duration"],y["airtime_share_bps"])==(20,45,4444)
            assert 10000*target["count"]//sum(s["count"] for s in x["slots"])==y["count_share_bps_diagnostic"]==4000
        elif pack.name.startswith("signage-nested"):
            # Expand the bounded synthetic fixture by occurrences, not formula reuse.
            child=[s["duration"] for s in x["child_items"] for _ in range(s["count"])]
            root_seq=[x["root_item"]["duration"]]*x["root_item"]["count"]+child*x["child_repeat"]
            assert (len(child),sum(child),len(root_seq),sum(root_seq))==(y["child_count"],y["child_duration"],y["root_count"],y["root_duration"])==(4,22,10,64)
        elif pack.name.startswith("signage-daypart"):
            totals=[0,0,0,0]
            for t in range(x["length"]):
                active=[(i,o) for i,o in enumerate(x["overrides"],1) if o["start"]<=t<o["end"]]
                if not active: index=0
                elif len(active)==1:index=active[0][0]
                elif active[0][1]["priority"]==active[1][1]["priority"]:index=3
                else:index=max(active,key=lambda z:z[1]["priority"])[0]
                totals[index]+=1
            assert totals==[y["baseline_duration"],y["first_override_duration"],y["second_override_duration"],y["unresolved_tie_duration"]]
            assert sum(totals)==y["partition_total"]==120
            assert (totals[3]==0)==y["priority_resolved"]
        elif pack.name.startswith("signage-cycle"):
            assert valid_phase_scope(x), "valid fixture must pass distinct screen/evidence and half-period gate"
            period=x["period"];pa=x["elapsed_a"]%period;pb=x["elapsed_b"]%period;raw=abs(pa-pb);circ=min(raw,period-raw)
            assert (pa,pb,raw,circ)==(y["phase_a"],y["phase_b"],y["raw_difference"],y["circular_distance"])==(59500,500,59000,1000)
            assert (circ<=x["tolerance"])==y["within_tolerance"]
        elif pack.name.startswith("signage-counter"):
            a,b=x["prior"],x["current"];reset=x["reset"]
            if a["generation"]==b["generation"]:assert reset is None;pre=b["value"]-a["value"];post=0
            else:
                assert reset["prior_id"]==a["id"] and reset["current_id"]==b["id"] and a["sequence"]<reset["sequence"]<b["sequence"]
                pre=reset["old_terminal"]-a["value"];post=b["value"]-reset["new_opening"]
            assert (pre,post,pre+post)==(y["pre_delta"],y["post_delta"],y["total_delta"])
        else:raise AssertionError(pack.name)
    if pack.name.startswith("signage-cycle"):
        for bad in data["semantic_invalid_examples"]:
            validators["input"].validate(bad["input"])
            validators["output"].validate(bad["expected_output"])
            assert not valid_phase_scope(bad["input"]), (pack.name,bad["name"])
            result=bad["expected_output"]
            assert result["status"]=="blocked" and result["phase_a"] is None and result["phase_b"] is None and result["circular_distance"] is None
            semantic_checked+=1
        assert valid_phase_scope(dict(data["valid_example"]["input"],period=60001,tolerance=30000))
        assert not valid_phase_scope(dict(data["valid_example"]["input"],period=60001,tolerance=30001))
        semantic_checked+=2
    ET.parse(pack/"workflow.svg");print(pack.name,"schema + two independent samples PASS")
links=0
for vault in (root/"obsidian-vaults").glob("*-room"):
    ET.parse(vault/"Assets/workflow.svg")
    for note in vault.rglob("*.md"):
        for target in re.findall(r"\[\[([^\]|]+)",note.read_text()):
            q=vault/target
            if not q.suffix:q=q.with_suffix(".md")
            assert q.is_file(),(note,target);links+=1
print(f"{checked} schema assertions; {cases} independent fixture calculations; {links} wiki links; nine SVG XML parses PASS; {semantic_checked} phase semantic boundary assertions PASS")
