"""Independent local synthetic arithmetic fixture oracle, no model or actual charts."""
from pathlib import Path
import json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
base=Path(__file__).resolve().parent;root=base.parent;checked=0;cases=0
def ceildiv(a,b):return (a+b-1)//b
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
        if pack.name.startswith("stitch-fabric"):
            bw=ceildiv(x["width_stitches"]*x["over_threads"]*254,x["threads_per_inch"]*10)
            bh=ceildiv(x["height_stitches"]*x["over_threads"]*254,x["threads_per_inch"]*10)
            w=bw+x["left_mm"]+x["right_mm"];h=bh+x["top_mm"]+x["bottom_mm"]
            assert (bw,bh,w,h)==(y["base_width_mm"],y["base_height_mm"],y["required_width_mm"],y["required_height_mm"])==(182,109,232,149)
            dx=x["piece_width_mm"]-w;dy=x["piece_height_mm"]-h
            assert (dx,dy)==(y["width_surplus_mm"],y["height_surplus_mm"])
            assert (dx>=0 and dy>=0)==y["fits"]
        elif pack.name.startswith("stitch-two-project"):
            out=[]
            for z in x["colors"]:
                combined=z["required_a_mm"]+z["required_b_mm"];deficit=max(0,combined-z["stock_mm"])
                out.append(dict(color=z["color"],combined_required_mm=combined,deficit_mm=deficit,pack_count=ceildiv(deficit,z["capacity_mm"])))
            assert out==y["color_results"]
            total=sum(z["deficit_mm"] for z in out);packs=sum(z["pack_count"] for z in out)
            assert (total,packs)==(y["total_deficit_mm"],y["per_color_pack_count"])
            assert ceildiv(total,x["colors"][0]["capacity_mm"])==y["pooled_lower_bound"]
        elif pack.name.startswith("stitch-continuous"):
            lengths=x["remnants_mm"];n=x["continuous_length_mm"];b=x["bundle_size"]
            segments=[v//n for v in lengths];actual=sum(segments)//b;pooled=sum(lengths)//(n*b)
            assert segments==y["individual_segments"] and actual==y["whole_bundles"] and pooled==y["pooled_bundles_diagnostic"]
            assert sum(lengths)-actual*n*b==y["actual_leftover_mm"] and sum(lengths)-pooled*n*b==y["pooled_leftover_mm"]
            assert max(0,x["request_bundles"]-actual)==y["request_shortfall"]
        elif pack.name.startswith("stitch-chart-page"):
            def cells(z):return {(a,b) for a in range(z["x1"],z["x2"]+1) for b in range(z["y1"],z["y2"]+1)}
            a=cells(x["page_a"]);b=cells(x["page_b"])
            assert (len(a),len(b),len(a&b),len(a|b),x["width"]*x["height"]-len(a|b))==(y["area_a"],y["area_b"],y["intersection_area"],y["union_area"],y["uncovered_area"])
            assert x["claimed_union"]-len(a|b)==y["claimed_minus_calculated"]
        elif pack.name.startswith("stitch-chart-center"):
            w,h=x["width"],x["height"]
            assert (w,h)==(y["expected_x2"],y["expected_y2"])
            assert (x["claimed_x2"]-w,x["claimed_y2"]-h)==(y["x_offset2"],y["y_offset2"])
            assert ("mid_cell" if w%2 else "boundary","mid_cell" if h%2 else "boundary")== (y["x_center_type"],y["y_center_type"])
        elif pack.name.startswith("stitch-thread-lot"):
            a,b=x["lot_a"]["unreserved"],x["lot_b"]["unreserved"];need=x["need"]
            assert (a+b,max(a,b),sum(z>=need for z in (a,b)))==(y["combined_unreserved"],y["largest_single_lot"],y["single_source_candidate_count"])
            p=max(0,need-(max(a,b) if x["single_source_required"]=="YES" else a+b))
            assert p==y["policy_shortfall"] and (p==0)==y["capacity_met"]
        else:raise AssertionError(pack.name)
    ET.parse(pack/"workflow.svg");print(pack.name,"schema + adverse/alternate fixture PASS")
links=0
for vault in (root/"obsidian-vaults").glob("*-room"):
    ET.parse(vault/"Assets/workflow.svg")
    for note in vault.rglob("*.md"):
        for target in re.findall(r"\[\[([^\]|]+)",note.read_text()):
            q=vault/target
            if not q.suffix:q=q.with_suffix(".md")
            assert q.is_file(),(note,target);links+=1
print(f"{checked} schema assertions; {cases} independent fixture calculations; {links} wiki links; nine SVG XML parses PASS")
