"""Independent fictional component arithmetic fixture checks; no actual recipe, model, food prep or network."""
from pathlib import Path
from fractions import Fraction
import json,re,xml.etree.ElementTree as ET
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
        if pack.name.startswith("bread-starter"):
            F=Fraction(x["original_starter_mass"]*10000,10000+x["old_hydration_bps"]);W=x["original_starter_mass"]-F
            newW=F*Fraction(x["new_hydration_bps"],10000);newmass=F+newW;fresh=x["old_fresh_water"]+W-newW
            assert (F,W,newW,newmass,fresh)==(y["original_flour"],y["original_water"],y["new_water"],y["new_starter_mass"],y["new_fresh_water"])==(100,70,100,200,270)
            assert fresh-x["claimed_new_fresh_water"]==y["water_claim_delta"]
        elif pack.name.startswith("bread-total-flour"):
            F=x["fresh_flour"]+x["starter_flour"];W=x["fresh_water"]+x["starter_water"];m=F+W+x["salt"]
            H=10000*W//F;S=10000*x["salt"]//F
            assert (F,W,m,H,S)==(y["total_flour"],y["total_water"],y["total_mass"],y["hydration_bps"],y["salt_bps"])==(450,330,789,7333,200)
            assert (10000*x["fresh_water"]//x["fresh_flour"],10000*x["salt"]//x["fresh_flour"])==(y["added_only_hydration_bps"],y["added_only_salt_bps"])==(7000,225)
        elif pack.name.startswith("bread-inverse"):
            F=Fraction(x["total_mass"]*10000,10000+x["hydration_bps"]+x["salt_bps"]+x["extra_bps"])
            a=[F,*[F*Fraction(x[k],10000) for k in ("hydration_bps","salt_bps","extra_bps")]]
            assert a==[y[k] for k in ("flour","water","salt","extra")]==[1000,700,20,80]
            assert sum(a)==x["total_mass"]==1800
            assert [v-x["claimed_"+k] for v,k in zip(a,("flour","water","salt","extra"))]==[y["component_deltas"][k] for k in ("flour","water","salt","extra")]
        elif pack.name.startswith("bread-flour-class"):
            A=Fraction(x["total_flour_target"]*x["class_a_bps"],10000);B=x["total_flour_target"]-A
            fa=A-x["starter_class_a"];fb=B-x["starter_class_b"]
            assert (A,B,fa,fb,fa+fb)==(y["target_a"],y["target_b"],y["fresh_a"],y["fresh_b"],y["fresh_total"])==(150,350,50,300,350)
            assert (fa-x["claimed_fresh_a"],fb-x["claimed_fresh_b"])==(y["fresh_a_delta"],y["fresh_b_delta"])
            assert A-160<0 and A+B-160>0 # adverse class-specific residual
        elif pack.name.startswith("bread-two-stage"):
            F,W=x["initial_flour"],x["initial_water"];res=[]
            for s in x["stages"]:
                assert s["remove_flour"]<=F and s["remove_water"]<=W
                F+=s["add_flour"]-s["remove_flour"];W+=s["add_water"]-s["remove_water"]
                res.append(dict(alias=s["alias"],calculated_flour=F,calculated_water=W,flour_delta=F-s["claimed_flour"],water_delta=W-s["claimed_water"]))
            assert res==y["stage_results"] and (F,W)==(y["final_flour"],y["final_water"])==(110,110)
        elif pack.name.startswith("bread-feed-ratio"):
            ratios=[x[k] for k in ("ratio_a","ratio_b","ratio_c")]
            components=[Fraction(x["total_mass"]*r,sum(ratios)) for r in ratios]
            left=x["total_mass"]-x["use_mass"]-x["reserve_mass"]
            assert components==[y[k] for k in ("component_a","component_b","component_c")]==[50,100,100]
            assert sum(components)==y["component_total"]==250 and left==y["leftover"]==20
            assert left-x["claimed_leftover"]==y["leftover_delta"]
        else:raise AssertionError(pack.name)
    ET.parse(pack/"workflow.svg");print(pack.name,"schema + two independent fixtures PASS")
links=0
for vault in (root/"obsidian-vaults").glob("*-room"):
    ET.parse(vault/"Assets/workflow.svg")
    for note in vault.rglob("*.md"):
        for target in re.findall(r"\[\[([^\]|]+)",note.read_text()):
            q=vault/target
            if not q.suffix:q=q.with_suffix(".md")
            assert q.is_file(),(note,target);links+=1
print(f"{checked} schema assertions; {cases} independent fixture calculations; {links} wiki links; nine SVG XML parses PASS")
