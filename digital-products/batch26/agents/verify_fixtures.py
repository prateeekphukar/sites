"""Independent local fixture/shape oracle. Run from any cwd; no network or model."""
from pathlib import Path
from collections import Counter
import json, re
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator, FormatChecker
base=Path(__file__).resolve().parent
root=base.parent
checked=0
for path in sorted(base.glob("*/fixtures.json")):
    pack=path.parent
    data=json.loads(path.read_text())
    for side in ("input","output"):
        schema=json.loads((pack/(side+".schema.json")).read_text())
        Draft202012Validator.check_schema(schema)
        validator=Draft202012Validator(schema,format_checker=FormatChecker())
        validator.validate(data["valid_example"]["input" if side=="input" else "expected_output"])
        checked+=1
        for invalid in data["invalid_"+side+"_examples"]:
            assert not validator.is_valid(invalid[side]), (pack.name,invalid["name"])
            checked+=1
    x=data["valid_example"]["input"]; y=data["valid_example"]["expected_output"]; rr=y["results"]
    if pack.name.startswith("archive-accession"):
        numbers=range(x["required_start"],x["required_end"]+1)
        valid=[r for r in x["disposition_records"] if r["record_id"] and x["required_start"]<=r["start"]<=r["end"]<=x["required_end"]]
        counts=[sum(r["start"]<=n<=r["end"] for r in valid) for n in numbers]
        assert counts==[1,1,2,1,1]
        assert (sum(c>=1 for c in counts),sum(c==1 for c in counts),sum(c>1 for c in counts),sum(c==0 for c in counts))==(y["union_covered_count"],y["exactly_one_count"],y["overlap_count"],y["gap_count"])==(5,4,1,0)
        assert not y["complete_scope"]
    elif pack.name.startswith("archive-multipart"):
        by_parent=[r for r in x["part_observations"] if r["parent"]=="P-A"]
        counts=Counter(a["ordinal"] for a in by_parent)
        assert [i for i in range(1,3) if not counts[i]]==rr[0]["missing_ordinals"]==[2]
        assert [i for i,v in counts.items() if v>1]==rr[0]["duplicate_ordinals"]==[1]
        copies=Counter(r["part_alias"] for r in x["part_observations"] if r["parent"])
        assert copies["PART-C"]==2
        assert rr[1]["state"]==rr[2]["state"]=="held_part_alias_conflict"
        assert sum(r["required_part_count"] for r in x["expected_parents"])==y["required_ordinal_count"]==6
    elif pack.name.startswith("archive-finding"):
        e=x["expected_folders"][1];o=x["current_observations"][1];m=x["move_records"][1]
        assert (e["new_series"],e["new_box"],e["new_slot"])==(o["series"],o["box"],o["slot"])
        assert e["old_box"]!=m["from_box"] and rr[1]["state"]=="held_prior_link"
        assert y["moved_count"]==y["unchanged_count"]==1
    elif pack.name.startswith("genealogy-source"):
        eligible=[r for r in x["citation_records"] if r["root"]=="ROOT-A"]
        assert len(eligible)==y["qualifying_citation_count"]==2
        roots={r["root"] for r in eligible}
        assert len(roots)==y["distinct_covered_root_count"]==1
        assert x["minimum_distinct_roots"]-len(roots)==y["shortfall"]==1
    elif pack.name.startswith("genealogy-search"):
        valid=[r for r in x["search_attempts"] if r["attempt_id"] and r["query_variant"]==x["query_variant"]]
        years=range(x["start_year"],x["end_year"]+1)
        completed=[sum(r["start_year"]<=year<=r["end_year"] and r["outcome"] in ("FOUND","NO_RESULT") for r in valid) for year in years]
        inaccessible=[sum(r["start_year"]<=year<=r["end_year"] and r["outcome"]=="INACCESSIBLE" for r in valid) for year in years]
        assert completed==[1,1,2,1,0,0] and inaccessible==[0,0,0,0,1,0]
        assert sum(n>0 for n in completed)==y["covered_year_count"]==4
        assert sum(n==0 for n in completed)==y["gap_year_count"]==2
    elif pack.name.startswith("genealogy-assertion"):
        by_key={r["assertion"]:r for r in x["required_assertions"] if r["requirement_id"]}
        eligible=[]
        for obs in x["review_observations"]:
            expected=by_key.get(obs["assertion"])
            if expected and obs["state"]=="REVIEWED" and all(obs[k]==expected[k] for k in ("value_alias","source_root","source_locator")):
                eligible.append(obs)
        assert len(eligible)==y["reviewed_count"]==3
        assert len({r["value_alias"] for r in eligible})==y["distinct_observed_value_count"]==2
        assert y["conflict_present"]
    else: raise AssertionError(pack.name)
    ET.parse(pack/"workflow.svg")
    print(pack.name, "schema + independent fixture PASS")
links=0
for vault in (root/"obsidian-vaults").glob("*-room"):
    ET.parse(vault/"Assets/workflow.svg")
    for note in vault.rglob("*.md"):
        for target in re.findall(r"\[\[([^\]|]+)",note.read_text()):
            p=vault/target
            if not p.suffix:p=p.with_suffix(".md")
            assert p.is_file(), (note,target)
            links+=1
print(f"{checked} schema assertions; 6 independent fixture calculations; {links} wiki links; 9 SVG XML parses PASS")
