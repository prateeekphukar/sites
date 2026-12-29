"""Independent local synthetic geometry arithmetic fixture oracle. No actual images, assets or model."""
from pathlib import Path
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
        if pack.name.startswith("sprite-grid"):
            uw=x["width"]-x["left"]-x["right"];uh=x["height"]-x["top"]-x["bottom"]
            cols=(uw+x["gap_x"])//(x["cell_width"]+x["gap_x"]);rows=(uh+x["gap_y"])//(x["cell_height"]+x["gap_y"])
            row,col=divmod(x["index"],cols);ox=x["left"]+col*(x["cell_width"]+x["gap_x"]);oy=x["top"]+row*(x["cell_height"]+x["gap_y"])
            assert(cols,rows,cols*rows,row,col,ox,oy)==(y["columns"],y["rows"],y["capacity"],y["row"],y["column"],y["x"],y["y"])==(3,3,9,1,2,36,15)
            assert oy-x["claimed_y"]==y["claim_deltas"]["y"]
        elif pack.name.startswith("sprite-trim"):
            lx=x["source_anchor_x"]-x["offset_x"];ly=x["source_anchor_y"]-x["offset_y"]
            assert (lx,ly)==(y["calculated_local_x"],y["calculated_local_y"])==(10,27)
            assert (lx+x["offset_x"],ly+x["offset_y"])==(y["reconstructed_source_x"],y["reconstructed_source_y"])==(16,35)
            assert not y["local_inside_crop"] and ly-x["claimed_local_y"]==y["local_y_delta"]
        elif pack.name.startswith("sprite-clockwise"):
            lx=x["height"]-1-x["v"];ly=x["u"];ax=x["origin_x"]+lx;ay=x["origin_y"]+ly
            assert (x["height"],x["width"],lx,ly,ax,ay)==(y["rotated_width"],y["rotated_height"],y["rotated_local_x"],y["rotated_local_y"],y["absolute_x"],y["absolute_y"])==(3,5,0,1,10,21)
            assert (ly,x["height"]-1-lx)==(y["inverse_u"],y["inverse_v"])==(1,2)
        elif pack.name.startswith("sprite-padded"):
            boxes=[];cells=[]
            for r in x["rectangles"]:
                l,t,ri,b=r["x"]-r["padding"],r["y"]-r["padding"],r["x"]+r["width"]+r["padding"],r["y"]+r["height"]+r["padding"]
                boxes.append((l,t,ri,b));cells.append({(u,v) for u in range(l,ri) for v in range(t,b)})
            assert all(len(c)==e["area"] for c,e in zip(cells,y["envelopes"]))
            overlap=len(cells[0]&cells[1]);assert overlap==y["overlap_area"] and (overlap==0)==y["disjoint"]
        elif pack.name.startswith("sprite-nine"):
            ew=x["left"]+x["right"];eh=x["top"]+x["bottom"]
            vals=(x["source_width"]-ew,x["source_height"]-eh,x["target_width"]-ew,x["target_height"]-eh)
            assert vals==(y["source_center_width"],y["source_center_height"],y["target_center_width"],y["target_center_height"])==(20,14,38,20)
            assert vals[3]-x["claimed_target_center_height"]==y["claim_deltas"]["target_height"]
        elif pack.name.startswith("sprite-pingpong"):
            frames=x["frames"];seq=frames+frames[-2:0:-1]
            assert [r["alias"] for r in seq]==y["expected_order"]==["A","B","C","B"]
            duration=sum(r["duration"] for r in seq);assert duration==y["expected_duration"]==470 and len(seq)==y["expected_count"]==4
            assert ([r["alias"] for r in seq]==x["claimed_order"])==y["order_matches"]
        else:raise AssertionError(pack.name)
    ET.parse(pack/"workflow.svg");print(pack.name,"schema + two fixture checks PASS")
links=0
for vault in (root/"obsidian-vaults").glob("*-room"):
    ET.parse(vault/"Assets/workflow.svg")
    for note in vault.rglob("*.md"):
        for target in re.findall(r"\[\[([^\]|]+)",note.read_text()):
            q=vault/target
            if not q.suffix:q=q.with_suffix(".md")
            assert q.is_file(),(note,target);links+=1
print(f"{checked} schema assertions; {cases} independent fixture calculations; {links} wiki links; nine SVG XML parses PASS")
