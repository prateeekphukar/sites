"""Independent local verification of fictional fixtures; no model, real scores or external actions."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
base=Path(__file__).resolve().parent;root=base.parent;checked=0;cases=0
pair=lambda a,b:tuple(sorted((a,b)))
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
        if pack.name.startswith("club-two-leg"):
            scores=Counter()
            for g in x["legs"]:scores[g["home"]]+=g["home_score"];scores[g["away"]]+=g["away_score"]
            a,b=scores[x["participant_a"]],scores[x["participant_b"]]
            assert (a,b)==(y["a_total"],y["b_total"])==(4,2)
            assert (a-x["claimed_a_total"],b-x["claimed_b_total"])==(y["a_claim_delta"],y["b_claim_delta"])
        elif pack.name.startswith("club-tied-trio"):
            pts=Counter();sf=Counter();sa=Counter()
            for g in x["games"]:
                a,b=g["home"],g["away"];u,v=g["home_score"],g["away_score"]
                sf[a]+=u;sf[b]+=v;sa[a]+=v;sa[b]+=u
                pts[a]+=3 if u>v else 1 if u==v else 0;pts[b]+=3 if v>u else 1 if u==v else 0
            derived=[dict(alias=t["alias"],mini_points=pts[t["alias"]],score_for=sf[t["alias"]],score_against=sa[t["alias"]],difference=sf[t["alias"]]-sa[t["alias"]],claims_match=pts[t["alias"]]==t["claimed_mini_points"] and sf[t["alias"]]-sa[t["alias"]]==t["claimed_diff"]) for t in x["teams"]]
            assert derived==y["mini_table"] and [z["difference"] for z in derived]==[2,-1,-1]
        elif pack.name.startswith("club-shared"):
            def key(t):return (t["points"],t["score_for"]-t["score_against"],t["score_for"])
            ranks=[1+sum(key(o)>key(t) for o in x["teams"]) for t in x["teams"]]
            assert ranks==[1,1,3,4] and ranks==[z["calculated_rank"] for z in y["ranks"]]
            assert sum(r==t["claimed_rank"] for r,t in zip(ranks,x["teams"]))==y["matched_claim_count"]
        elif pack.name.startswith("club-semifinal"):
            def winner(g):return g["home"] if g["home_score"]>g["away_score"] else g["away"] if g["away_score"]>g["home_score"] else None
            a,b=winner(x["semifinal_1"]),winner(x["semifinal_2"])
            assert (a,b)==(y["semifinal_1_winner"],y["semifinal_2_winner"])==("A","D")
            assert (a==x["final_slot_1"],b==x["final_slot_2"])==(y["slot_1_match"],y["slot_2_match"])
        elif pack.name.startswith("club-three-team"):
            aliases=set(x["aliases"]);valid=[];played=Counter();byes=Counter()
            for z in x["rounds"]:
                valid.append(dict(round=z["round"],partition_valid=set(z["played"]+[z["bye"]])==aliases and len(set(z["played"]+[z["bye"]]))==3))
                played[pair(*z["played"])]+=1;byes[z["bye"]]+=1
            assert valid==y["round_results"]
            assert sorted(a for a in aliases if byes[a]==0)==y["missing_byes"] and sorted(a for a in aliases if byes[a]>1)==y["repeated_byes"]
            assert [list(a) for a in sorted(combinations(sorted(aliases),2)) if played[a]!=1]==[]
        elif pack.name.startswith("club-four-player"):
            partners=Counter();opponents=Counter();aliases=set(x["aliases"])
            for z in x["rounds"]:
                assert set(z["pair_one"]+z["pair_two"])==aliases
                partners[pair(*z["pair_one"])]+=1;partners[pair(*z["pair_two"])]+=1
                for a in z["pair_one"]:
                    for b in z["pair_two"]:opponents[pair(a,b)]+=1
            expected=list(combinations(sorted(aliases),2))
            assert [dict(pair=list(a),count=partners[a]) for a in expected]==y["partner_pair_counts"]
            assert [dict(pair=list(a),count=opponents[a]) for a in expected]==y["opponent_pair_counts"]
            assert [list(a) for a in expected if partners[a]==0]==y["missing_partner_pairs"]
            assert [list(a) for a in expected if partners[a]>1]==y["repeated_partner_pairs"]
            assert [list(a) for a in expected if opponents[a]<2]==y["missing_or_under_opponent_pairs"]
            assert [list(a) for a in expected if opponents[a]>2]==y["repeated_or_over_opponent_pairs"]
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
