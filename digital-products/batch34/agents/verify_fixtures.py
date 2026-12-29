"""Independent fixture arithmetic/schema oracle, no model or actual pattern."""
from pathlib import Path
import json,re,xml.etree.ElementTree as ET
from collections import Counter
from jsonschema import Draft202012Validator,FormatChecker
base=Path(__file__).resolve().parent;root=base.parent;checked=0;cases=0
for p in sorted(base.glob("*/fixtures.json")):
    pack=p.parent;data=json.loads(p.read_text());validators={}
    for side in ("input","output"):
        schema=json.loads((pack/(side+".schema.json")).read_text());Draft202012Validator.check_schema(schema)
        v=Draft202012Validator(schema,format_checker=FormatChecker());validators[side]=v
        v.validate(data["valid_example"]["input" if side=="input" else "expected_output"]);checked+=1
        for bad in data["invalid_"+side+"_examples"]:
            assert not v.is_valid(bad[side]),(pack.name,bad["name"]);checked+=1
    for case in [data["valid_example"],*data["additional_valid_examples"]]:
        x=case["input"];y=case["expected_output"];validators["input"].validate(x);validators["output"].validate(y);checked+=2;cases+=1
        if pack.name.startswith("quilt-block"):
            start=x["top_left"];other="A" if start=="B" else "B"
            counts=Counter(start if (r+c)%2==0 else other for r in range(x["rows"]) for c in range(x["columns"]))
            assert (counts["A"],counts["B"])==(y["calculated_a"],y["calculated_b"])==(7,8)
            assert (counts["A"]-x["claimed_a"],counts["B"]-x["claimed_b"])==(y["a_difference"],y["b_difference"])
        elif pack.name.startswith("quilt-sashing"):
            R,C=x["rows"],x["columns"]
            H=len([(r,c) for r in range(R-1) for c in range(C)])
            V=len([(r,c) for r in range(R) for c in range(C-1)])
            K=len([(r,c) for r in range(R-1) for c in range(C-1)])
            assert (H,V,K)==(y["horizontal"],y["vertical"],y["cornerstones"])
        elif pack.name.startswith("quilt-sequential"):
            W,H=x["base_width"],x["base_height"];res=[]
            for t in x["tiers"]:
                W+=t["left"]+t["right"];H+=t["top"]+t["bottom"]
                res.append(dict(tier=t["tier"],calculated_width=W,calculated_height=H,width_delta=W-t["claim_width"],height_delta=H-t["claim_height"]))
            assert res==y["tier_results"] and (W,H)==(y["final_width"],y["final_height"])==(1050,930)
            assert all(r["width_delta"]==r["height_delta"]==0 for r in res)==y["claims_match"]
        elif pack.name.startswith("quilt-backing"):
            widths=[p["width"] for p in x["panels"]];heights=[p["height"] for p in x["panels"]]
            w=sum(widths)-x["overlap_1"]-x["overlap_2"];h=min(heights)
            assert (w,h)==(y["net_width"],y["net_height"])==(1150,900)
            assert (w-x["claimed_width"],h-x["claimed_height"])==(y["width_claim_delta"],y["height_claim_delta"])
            assert (w>=x["target_width"] and h>=x["target_height"])==y["both_axes_meet"]
        elif pack.name.startswith("quilt-binding"):
            raw=x["strip_count"]*x["strip_length"];closed=raw-x["strip_count"]*x["overlap"];op=raw-(x["strip_count"]-1)*x["overlap"]
            p=2*(x["width"]+x["height"])
            assert (raw,closed,op,p)==(y["raw_strip_total"],y["closed_net"],y["open_net_diagnostic"],y["perimeter"])==(1075,1000,1015,1000)
            assert closed-x["claimed_closed_net"]==y["net_claim_delta"]
        elif pack.name.startswith("quilt-precut"):
            floors=[z["stock"]//z["required_per_bundle"] for z in x["components"]];cap=min(floors)
            left=[z["stock"]-cap*z["required_per_bundle"] for z in x["components"]]
            assert floors==[r["individual_floor"] for r in y["components"]]==[5,3,4]
            assert cap==y["capacity"]==3 and left==[r["leftover"] for r in y["components"]]==[5,0,5]
            assert max(0,x["target_bundles"]-cap)==y["target_shortfall"]
        else:raise AssertionError(pack.name)
    ET.parse(pack/"workflow.svg");print(pack.name,"schema + two independent sample PASS")
links=0
for vault in (root/"obsidian-vaults").glob("*-room"):
    ET.parse(vault/"Assets/workflow.svg")
    for note in vault.rglob("*.md"):
        for target in re.findall(r"\[\[([^\]|]+)",note.read_text()):
            q=vault/target
            if not q.suffix:q=q.with_suffix(".md")
            assert q.is_file(),(note,target);links+=1
print(f"{checked} schema assertions; {cases} independent fixture calculations; {links} wiki links; nine SVG XML parses PASS")
