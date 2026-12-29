"""Independent local synthetic fixture/shape oracle. No actual files besides these template fixtures; no URL, app or model access."""
from pathlib import Path
from collections import Counter, deque
import json, re, xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator, FormatChecker
base=Path(__file__).resolve().parent; root=base.parent; checked=0
for p in sorted(base.glob("*/fixtures.json")):
    pack=p.parent; data=json.loads(p.read_text())
    for side in ("input","output"):
        schema=json.loads((pack/(side+".schema.json")).read_text())
        Draft202012Validator.check_schema(schema)
        v=Draft202012Validator(schema,format_checker=FormatChecker())
        v.validate(data["valid_example"]["input" if side=="input" else "expected_output"]);checked+=1
        for bad in data["invalid_"+side+"_examples"]:
            assert not v.is_valid(bad[side]), (pack.name,bad["name"]);checked+=1
    x=data["valid_example"]["input"];y=data["valid_example"]["expected_output"];rr=y["results"]
    if pack.name.startswith("digital-package-portable"):
        valid={}
        reserved={"con","prn","aux","nul",*{f"com{i}" for i in range(1,10)},*{f"lpt{i}" for i in range(1,10)}}
        for f in x["file_records"]:
            if not f["file_id"]:continue
            components=f["relative_path"].split("/")
            if not 1<=len(components)<=4 or any(not re.fullmatch(r"[A-Za-z0-9_.-]+",c) or c.startswith(".") or c.endswith(".") or c.lower().split(".")[0] in reserved for c in components):continue
            valid[f["file_id"]]=tuple(c.lower() for c in components)
        conflicts={k:set() for k in valid}
        for k,a in valid.items():
            for l,b in valid.items():
                if k!=l and (a==b or a==b[:len(a)] or b==a[:len(b)]):conflicts[k].add(l)
        assert len(valid)==y["valid_path_count"]==6
        assert len(set(valid.values()))==y["canonical_destination_count"]==5
        assert sum(bool(c) for c in conflicts.values())==y["collision_count"]==4
        assert conflicts["F1"]=={"F2"} and conflicts["F3"]=={"F4"} and "F5" not in valid and not conflicts["F7"]
    elif pack.name.startswith("digital-package-measured"):
        packed=[r["packed_bytes"] for r in x["measured_attachments"]]
        raw=[r["raw_estimated_bytes"] for r in x["required_slots"]]
        assert sum(packed)==y["packed_total_bytes"]==18 and sum(raw)==y["raw_total_bytes"]==21
        assert x["total_byte_limit"]-sum(packed)==y["total_headroom_bytes"]==2
        assert packed[0]-raw[0]==rr[0]["delta_bytes"]==-3
        assert x["max_per_attachment_bytes"]-packed[0]==rr[0]["slot_headroom_bytes"]==-2
        assert y["count_gate"] and y["total_gate"] and not y["per_slot_gate"]
    elif pack.name.startswith("digital-edition"):
        counts=Counter((r["item"],r["format_alias"]) for r in x["delivered_files"])
        required={(r["item"],r["format_alias"]) for r in x["required_item_formats"]}
        items={r["item"] for r in x["required_items"]}
        assert len(x["delivered_files"])==y["raw_file_count"]==4
        assert len(items)==y["declared_item_count"]==2 and x["claimed_logical_count"]!=len(items)
        assert sum(counts[k]==1 for k in required)==y["exact_once_pair_count"]==2
        assert sum(all(counts[k]==1 for k in required if k[0]==i) for i in items)==y["fully_complete_item_count"]==0
    elif pack.name.startswith("digital-workbook"):
        exp={r["field"]:r for r in x["required_fields"]};blank={r["field"]:r for r in x["blank_records"]};demo={r["field"]:r for r in x["demo_records"]}
        valid=leaks=structural=0
        for k,r in exp.items():
            if not r["requirement_id"]:continue
            a,b=blank[k],demo[k]
            if r["role"] in ("INPUT_EMPTY","INPUT_SAMPLE"):
                if a["presence"]=="SAMPLE":leaks+=1
                elif a["presence"]=="EMPTY" and b["presence"] in (("EMPTY","SAMPLE") if r["role"]=="INPUT_EMPTY" else ("SAMPLE",)):valid+=1
            elif a["token"]==b["token"]==r["expected_token"] and a["presence"]==b["presence"]==r["role"]:valid+=1
            else:structural+=1
        assert (valid,leaks,structural)==(y["valid_role_pair_count"],y["blank_sample_leak_count"],y["structural_mismatch_count"])==(2,1,1)
    elif pack.name.startswith("digital-package-start"):
        graph={n["node"]:[] for n in x["nodes"]}
        for e in x["edges"]:graph[e["from_node"]].append(e["to_node"])
        def walk(start, positive=False):
            q=deque((n,1) for n in graph[start]) if positive else deque([(start,0)])
            seen={}
            while q:
                n,d=q.popleft()
                if n in seen:continue
                seen[n]=d;q.extend((m,d+1) for m in graph[n])
            return seen
        dist=walk(x["start_node"])
        assert dist=={"A":0,"B":1,"C":1}
        from_guide=walk(x["guide_node"])
        req={n["node"] for n in x["nodes"] if n["required_status"]=="required"}
        via={n for n in req if x["guide_node"] in dist and n in from_guide}
        guide=x["guide_node"];start=x["start_node"]
        def bypass_walk():
            q=deque([start]);seen=set()
            while q:
                n=q.popleft()
                if n==guide or n in seen:continue
                seen.add(n);q.extend(m for m in graph[n] if m!=guide)
            return seen
        assert len(req & set(dist))==y["raw_reachable_required_count"]==1
        assert len(via)==y["via_guide_required_count"]==0
        assert len(req & bypass_walk())==y["bypass_reachable_required_count"]==1
        assert next(r for r in rr if r["key"]=="B")["state"]=="held_missing_guide_route"
        cycles=[n for n in graph if n not in dist and n in walk(n,True)]
        assert cycles==["D"] and y["disconnected_cycle_member_count"]==1
        graph["C"].append("B")
        assert "B" in walk("C") and dist["C"]+walk("C")["B"]==2 and "B" in bypass_walk()
    elif pack.name.startswith("digital-buyer"):
        required={r["capability"] for r in x["required_capabilities"]}
        routes={r["route"]:{o["capability"] for o in x["capability_observations"] if o["route"]==r["route"] and o["state"]=="SUPPORTED"} for r in x["expected_routes"]}
        assert len(set.union(*routes.values()))==y["union_supported_capability_count"]==3
        assert sum(required<=s for s in routes.values())==y["eligible_route_count"]==0
        routes["ROUTE-B"].add("FREE");assert sum(required<=s for s in routes.values())==1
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
print(f"{checked} schema assertions; six independent fixture calculations; {links} wiki links; nine SVG XML parses PASS")
