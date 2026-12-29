"""Independent synthetic arithmetic fixture oracle. No actual financial records or actions."""
from pathlib import Path
import json,re,xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator,FormatChecker
base=Path(__file__).resolve().parent;root=base.parent;checked=0;cases=0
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
        if pack.name.startswith("return-order-discount"):
            total=sum(z["gross"] for z in x["lines"]);D=x["discount"]
            bases=[D*z["gross"]//total for z in x["lines"]];remainders=[D*z["gross"]%total for z in x["lines"]]
            extra=D-sum(bases);order=sorted(range(3),key=lambda i:(-remainders[i],x["lines"][i]["priority"]))
            shares=[bases[i]+int(i in order[:extra]) for i in range(3)]
            assert shares==[z["expected_discount"] for z in y["lines"]]
            assert bases==[z["base_floor"] for z in y["lines"]] and remainders==[z["remainder"] for z in y["lines"]]
            assert sum(shares)==D==y["allocated_discount_total"] and total-D==y["net_total"]
            assert all(s==r["claimed_discount"] for s,r in zip(shares,x["lines"]))==y["claims_match"]
        elif pack.name.startswith("return-partial"):
            a,b=x["events"];N=x["original_net"];Q=x["original_quantity"]
            first=N*a["quantity"]//Q;cum=N*(a["quantity"]+b["quantity"])//Q;second=cum-first
            assert (first,second,cum)==(y["first_expected"],y["second_expected"],y["cumulative_expected"])==(33,67,100)
            assert (first-a["claimed_minor_units"],second-b["claimed_minor_units"])==(y["first_delta"],y["second_delta"])
        elif pack.name.startswith("return-split"):
            rem=[r["capture"]-r["prior_settled"] for r in x["tenders"]]
            later=[r["later_recorded"] for r in x["tenders"]]
            excess=[max(0,b-a) for a,b in zip(rem,later)]
            assert rem==[r["remaining"] for r in y["tenders"]] and excess==[r["excess"] for r in y["tenders"]]
            assert (sum(rem),sum(later))==(y["pooled_remaining"],y["pooled_later"])
            assert (not any(excess))==y["per_tender_gate"]
        elif pack.name.startswith("return-linked"):
            comp=x["compensation"]
            nets=[s["amount"]-(comp["amount"] if s["alias"]==comp["linked_original"] else 0) for s in x["settled"]]
            assert nets==[s["expected_net"] for s in y["settled_results"]]==[100,20]
            assert sum(nets)==y["combined_net"]==120
            assert [n-s["claimed_net"] for n,s in zip(nets,x["settled"])]==[r["delta"] for r in y["settled_results"]]
        elif pack.name.startswith("return-original-sale"):
            cohort=[o for o in x["orders"] if x["window_start"]<=o["sale_day"]<x["window_end"]]
            denom=sum(o["sold_quantity"] for o in cohort);num=sum(o["return_quantity"] for o in cohort if o["return_day"]<=x["cutoff"])
            excluded=sum(o["return_quantity"] for o in x["orders"] if o not in cohort)
            after=sum(o["return_quantity"] for o in cohort if o["return_day"]>x["cutoff"])
            assert (denom,num,excluded,after)==(y["cohort_sold_units"],y["cohort_returned_units"],y["outside_cohort_return_units"],y["after_cutoff_cohort_return_units"])
            assert (10000*num//denom if denom else None)==y["cohort_rate_bps"]
            c=x["recorded_claim"];assert (denom,num,y["cohort_rate_bps"])==(c["sold"],c["returned"],c["rate_bps"]) if y["claims_match"] else (denom,num,y["cohort_rate_bps"])!=(c["sold"],c["returned"],c["rate_bps"])
        elif pack.name.startswith("return-cash"):
            cash=x["refund"]+x["freight"]+x["processing"]-x["received_cash_credit"]
            adjusted=cash-x["noncash_recovery"]
            assert (cash,adjusted)==(y["cash_impact"],y["adjusted_impact"])==(1250,850)
            assert (cash-x["claimed_cash_impact"],adjusted-x["claimed_adjusted_impact"])==(y["cash_claim_delta"],y["adjusted_claim_delta"])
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
