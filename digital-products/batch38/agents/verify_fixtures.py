"""Independent fixture arithmetic and schema oracle; fictional parcel metadata, no shipment or model."""
from pathlib import Path
from math import prod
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
        if pack.name.startswith("parcel-outer"):
            dims=[x[k] for k in ("x","y","z")];g=x["step"];rounded=[((a+g-1)//g)*g for a in dims]
            raw=prod(dims);quant=prod(rounded)
            assert rounded==[y["rounded_x"],y["rounded_y"],y["rounded_z"]]==[110,210,300]
            assert (raw,quant,quant-raw)==(y["raw_volume"],y["grid_volume"],y["delta_volume"])==(6130397,6930000,799603)
            assert quant-raw-x["claimed_delta"]==y["delta_claim_delta"]
        elif pack.name.startswith("parcel-piece"):
            records=x["parcels"];P=sum(max(a["actual"],a["proxy"]) for a in records)
            G=max(sum(a["actual"] for a in records),sum(a["proxy"] for a in records))
            assert (P,G,P-G)==(y["piece_max_sum"],y["group_max"],y["gap"])==(17,12,5)
            assert P-x["claimed_piece_max_sum"]==y["piece_claim_delta"]
        elif pack.name.startswith("parcel-sorted-axis"):
            a,b,c=sorted(x[k] for k in ("x","y","z"));g=2*(a+b)
            assert (c,g,c+g)==(y["longest"],y["girth"],y["length_plus_girth"])==(300,620,920)
        elif pack.name.startswith("parcel-volume"):
            lo=prod(x["lower"].values());hi=prod(x["upper"].values());t=x["threshold"]
            state="BELOW" if hi<t else "AT_OR_ABOVE" if lo>=t else "STRADDLES"
            assert (lo,hi,state)==(y["min_volume"],y["max_volume"],y["classification"])==(6000,7161,"STRADDLES")
            assert (state==x["claimed_classification"])==y["classification_matches"]
        elif pack.name.startswith("parcel-parent"):
            p1,p2=x["parents"];children=lambda p:sum(c["gross"] for c in p["children"])
            r1=p1["gross"]-children(p1);r2=p2["gross"]-children(p2)
            par=p1["gross"]+p2["gross"];mixed=par+children(p1)+children(p2)
            assert (r1,r2,par,mixed,mixed-par)==(y["residual_a"],y["residual_b"],y["parent_only_total"],y["mixed_total"],y["double_count"])==(300,300,1800,3000,1200)
            assert mixed-par-x["claimed_double_count"]==y["claim_deltas"]["double_count"]
        elif pack.name.startswith("parcel-sorted-snapshot"):
            a,b=[sorted(s["axes"]) for s in x["snapshots"]];diff=[abs(i-j) for i,j in zip(a,b)]
            assert diff==y["paired_abs_deltas"]==[1,1,2]
            assert max(diff)==y["max_delta"]==2 and (max(diff)<=x["tolerance"])==y["within_tolerance"]
        else:raise AssertionError(pack.name)
    ET.parse(pack/"workflow.svg");print(pack.name,"schema + two independent fixture checks PASS")
links=0
for vault in (root/"obsidian-vaults").glob("*-room"):
    ET.parse(vault/"Assets/workflow.svg")
    for note in vault.rglob("*.md"):
        for target in re.findall(r"\[\[([^\]|]+)",note.read_text()):
            q=vault/target
            if not q.suffix:q=q.with_suffix(".md")
            assert q.is_file(),(note,target);links+=1
print(f"{checked} schema assertions; {cases} independent fixture calculations; {links} wiki links; nine SVG parses PASS")
