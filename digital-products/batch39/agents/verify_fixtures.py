"""Independent local schema/fixture oracle; no actual flowers, purchasing or model."""
from pathlib import Path
from math import gcd,lcm
import json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
base=Path(__file__).resolve().parent;root=base.parent;checked=0;cases=0
def ceildiv(a,b):return (a+b-1)//b
for p in sorted(base.glob("*/fixtures.json")):
    pack=p.parent;data=json.loads(p.read_text());validators={}
    for side in ("input","output"):
        schema=json.loads((pack/(side+".schema.json")).read_text());Draft202012Validator.check_schema(schema)
        assert all(k in schema["properties"] for k in schema["required"])
        v=Draft202012Validator(schema,format_checker=FormatChecker());validators[side]=v
        v.validate(data["valid_example"]["input" if side=="input" else "expected_output"]);checked+=1
        for bad in data["invalid_"+side+"_examples"]:
            assert not v.is_valid(bad[side]),(pack.name,bad["name"]);checked+=1
    for case in [data["valid_example"],*data["additional_valid_examples"]]:
        x=case["input"];y=case["expected_output"];validators["input"].validate(x);validators["output"].validate(y);checked+=2;cases+=1
        if pack.name.startswith("floral-loss"):
            a=ceildiv(x["N"]*(10000+x["p_bps"]),10000);g=ceildiv(x["N"]*10000,10000-x["p_bps"])
            assert (a,g,g-a)==(y["additive"],y["grossup"],y["gap"])==(99,100,1)
        elif pack.name.startswith("floral-two-bunch"):
            A,B=x["packs"];D=x["demand"];options=[]
            for i in range(A["cap"]+1):
                for j in range(B["cap"]+1):
                    t=i*A["size"]+j*B["size"]
                    if t>=D:options.append((t-D,i+j,i,j,t))
            if not options:
                assert not y["feasible"] and y["status"]=="needs_information"
                assert all(y[k] is None for k in ("i","j","total","excess"))
            else:
                e,_,i,j,t=min(options)
                assert (i,j,t,e,True)==(y["i"],y["j"],y["total"],y["excess"],y["feasible"])
        elif pack.name.startswith("floral-two-variety"):
            a,b=x["varieties"];c1=a["b"]//gcd(a["a"],a["b"]);c2=b["b"]//gcd(b["a"],b["b"]);L=lcm(c1,c2)
            assert (c1,c2,L,L*a["a"]//a["b"],L*b["a"]//b["b"])==(y["c1"],y["c2"],y["cycle"],y["bunch_1"],y["bunch_2"])==(5,3,15,9,5)
        elif pack.name.startswith("floral-integer-substitution"):
            k=min((x["need"]-x["primary"])//x["original_per_group"],x["available_sub"]//x["sub_per_group"])
            eq=k*x["original_per_group"];used=k*x["sub_per_group"]
            assert (k,eq,used,x["need"]-x["primary"]-eq,x["available_sub"]-used)==(y["groups"],y["equivalent"],y["used"],y["unmet"],y["unused"])==(3,6,9,3,1)
        elif pack.name.startswith("floral-balanced"):
            q,r=divmod(x["total"],x["n"]);mx=q+int(r>0)
            assert (q,r,x["n"]-r,r,mx,q>=x["lo"] and mx<=x["hi"])==(y["q"],y["r"],y["low_count"],y["high_count"],y["maximum"],y["within"])
            if not y["within"]:assert y["status"]=="needs_information"
        elif pack.name.startswith("floral-two-role"):
            a=max(0,x["role_a"]["demand"]-x["role_a"]["dedicated"]);b=max(0,x["role_b"]["demand"]-x["role_b"]["dedicated"]);S=x["flex_pool"]["supply"]
            u=max(0,a+b-S);v=max(0,S-a-b);covered=x["role_a"]["demand"]+x["role_b"]["demand"]-u
            assert (a,b,u,v,covered)==(y["deficit_a"],y["deficit_b"],y["uncovered"],y["unused_flex"],y["covered"])
            if u>0:assert y["status"]=="needs_information"
        else:raise AssertionError(pack.name)
    ET.parse(pack/"workflow.svg");print(pack.name,"schema + independent samples PASS")
links=0
for vault in (root/"obsidian-vaults").glob("*-room"):
    ET.parse(vault/"Assets/workflow.svg")
    for note in vault.rglob("*.md"):
        for target in re.findall(r"\[\[([^\]|]+)",note.read_text()):
            q=vault/target
            if not q.suffix:q=q.with_suffix(".md")
            assert q.is_file(),(note,target);links+=1
print(f"{checked} schema assertions; {cases} independent fixture calculations; {links} wiki links; nine SVG XML parses PASS")
