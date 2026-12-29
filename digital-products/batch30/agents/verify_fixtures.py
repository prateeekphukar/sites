"""Independent checks of original tiny fixture inputs only; no model, solving or external data."""
from pathlib import Path
from collections import Counter
import json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
base=Path(__file__).resolve().parent;root=base.parent
checked=0;cases=0
for p in sorted(base.glob("*/fixtures.json")):
    pack=p.parent;data=json.loads(p.read_text())
    validators={}
    for side in ("input","output"):
        schema=json.loads((pack/(side+".schema.json")).read_text())
        Draft202012Validator.check_schema(schema);v=Draft202012Validator(schema,format_checker=FormatChecker());validators[side]=v
        v.validate(data["valid_example"]["input" if side=="input" else "expected_output"]);checked+=1
        for bad in data["invalid_"+side+"_examples"]:
            assert not v.is_valid(bad[side]),(pack.name,bad["name"]);checked+=1
    for case in [data["valid_example"],*data["additional_valid_examples"]]:
        x=case["input"];y=case["expected_output"]
        validators["input"].validate(x);validators["output"].validate(y);checked+=2;cases+=1
        if pack.name.startswith("puzzle-crossword-shared"):
            entries=x["entries"];assert len(entries)==3
            assert len({(e["r"],e["c"],e["direction"]) for e in entries})==3
            starts=sorted({(e["r"],e["c"]) for e in entries})
            rank={s:i+1 for i,s in enumerate(starts)}
            numbers=[rank[(e["r"],e["c"])] for e in entries]
            assert numbers==[1,1,2]
            assert numbers==[r["expected_number"] for r in y["results"]]
            matches=sum(e["recorded_number"]==n for e,n in zip(entries,numbers))
            assert matches==y["matched_count"] and len(entries)-matches==y["held_count"]
        elif pack.name.startswith("puzzle-crossword-intersection"):
            a,b=x["across"],x["down"];ai=b["c"]-a["c"];bi=a["r"]-b["r"]
            cross=0<=ai<len(a["text"]) and 0<=bi<len(b["text"])
            assert cross==y["crossing_exists"] and (ai,bi)==(y["across_offset"],y["down_offset"])
            assert (a["text"][ai],b["text"][bi])==(y["across_letter"],y["down_letter"])
            assert int(a["text"][ai]==b["text"][bi])==y["match_count"]
        elif pack.name.startswith("puzzle-wordsearch"):
            vectors={"N":(-1,0),"NE":(-1,1),"E":(0,1),"SE":(1,1),"S":(1,0),"SW":(1,-1),"W":(0,-1),"NW":(-1,-1)}
            paths=0;matches=[]
            for r in range(4):
                for c in range(4):
                    for d,(dr,dc) in vectors.items():
                        if not(0<=r+2*dr<4 and 0<=c+2*dc<4):continue
                        paths+=1
                        s="".join(x["grid"][r+i*dr][c+i*dc] for i in range(3))
                        if s==x["target"]:matches.append(dict(r=r+1,c=c+1,direction=d))
            assert paths==y["directed_paths_examined"]==48 and matches==y["matches"]
            assert len(matches)==y["occurrence_count"] and (x["claim"] in matches)==y["claimed_key_matches"]
            assert int(not(len(matches)==1 and matches[0]==x["claim"]))==y["held_count"]
        elif pack.name.startswith("puzzle-scramble"):
            a,b=Counter(x["source"]),Counter(x["candidate"])
            chars="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            assert [a[c] for c in chars]==y["source_histogram"] and [b[c] for c in chars]==y["candidate_histogram"]
            assert [c for c in chars if a[c]!=b[c]]==y["mismatch_letters"]
            assert (a==b)==y["multiset_matches"] and (x["source"]!=x["candidate"])==y["different_order"]
        elif pack.name.startswith("puzzle-bingo"):
            a,b=set(x["card_a"]),set(x["card_b"]);assert len(a)==len(b)==8 and "FREE" not in a|b
            assert sorted(a&b)==y["overlap_tokens"] and len(a&b)==y["overlap_count"]==6
            assert len(a-b)==y["exclusive_a_count"]==2 and len(b-a)==y["exclusive_b_count"]==2
            assert max(0,len(a&b)-x["overlap_cap"])==y["excess_over_cap"]
        elif pack.name.startswith("puzzle-mini-sudoku"):
            a=x["solution"];v={1,2,3,4}
            rows=[i+1 for i,r in enumerate(a) if set(r)!=v]
            cols=[c+1 for c in range(4) if {a[r][c] for r in range(4)}!=v]
            boxes=[]
            for i,(r,c) in enumerate(((0,0),(0,2),(2,0),(2,2)),1):
                if {a[r+dr][c+dc] for dr in range(2) for dc in range(2)}!=v:boxes.append(i)
            clue_count=sum(v!=0 for row in x["clues"] for v in row)
            conflicts=[dict(r=r+1,c=c+1) for r in range(4) for c in range(4) if x["clues"][r][c] and x["clues"][r][c]!=a[r][c]]
            assert rows==y["invalid_rows"] and cols==y["invalid_columns"] and boxes==y["invalid_boxes"]
            assert clue_count==y["clue_count"] and conflicts==y["clue_mismatches"] and clue_count-len(conflicts)==y["matching_clue_count"]
        else:raise AssertionError(pack.name)
    ET.parse(pack/"workflow.svg");print(pack.name,"schema + adverse/positive fixture PASS")
links=0
for vault in (root/"obsidian-vaults").glob("*-room"):
    ET.parse(vault/"Assets/workflow.svg")
    for note in vault.rglob("*.md"):
        for target in re.findall(r"\[\[([^\]|]+)",note.read_text()):
            q=vault/target
            if not q.suffix:q=q.with_suffix(".md")
            assert q.is_file(),(note,target);links+=1
print(f"{checked} schema assertions; {cases} independent fixture calculations; {links} wiki links; nine SVG XML parses PASS")
