#!/usr/bin/env python3
"""Peedeefff Mini Automations — five local read-only CSV report commands."""
import argparse
import csv
import json
import re
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

def day(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("Dates must use YYYY-MM-DD")
    return date.fromisoformat(value)

def amount(value):
    try:
        n = Decimal(value)
        if not n.is_finite() or n < 0 or n != n.quantize(Decimal("0.01")):
            raise ValueError("Use nonnegative amounts with at most two decimal places")
        return n
    except (InvalidOperation, TypeError):
        raise ValueError("Invalid amount") from None

def money(n):
    return str(n.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

def currency(value):
    v = value.strip().upper()
    if not re.fullmatch("[A-Z]{3}", v):
        raise ValueError("Currency must be a three-letter code")
    return v

def required(row, keys):
    if any(not row.get(k, "").strip() for k in keys):
        raise ValueError("Missing required value: " + ", ".join(keys))

def invoices(rows, today):
    items, totals, seen = [], defaultdict(Decimal), set()
    for r in rows:
        required(r, ["invoice_id", "client", "due", "total", "paid", "currency"])
        key = r["invoice_id"].strip()
        if key in seen:
            raise ValueError("Duplicate invoice_id: " + key)
        seen.add(key)
        due, cur = day(r["due"]), currency(r["currency"])
        total, paid = amount(r["total"]), amount(r["paid"])
        if paid > total:
            raise ValueError("Paid amount exceeds invoice total")
        balance = total - paid
        if due < today and balance:
            totals[cur] += balance
            items.append(dict(invoice_id=key, client=r["client"], due=due.isoformat(),
                              days_overdue=(today-due).days, balance=money(balance), currency=cur))
    return dict(overdue=sorted(items,key=lambda x:(-x["days_overdue"],x["invoice_id"])),
                balance_by_currency={c:money(v) for c,v in sorted(totals.items())})

def renewals(rows, today):
    items, totals, seen = [], defaultdict(Decimal), set()
    rates = {"weekly": Decimal(52)/12, "monthly": Decimal(1), "annual": Decimal(1)/12}
    for r in rows:
        required(r, ["subscription","amount","currency","frequency","next_due"])
        key = r["subscription"].strip().casefold()
        if key in seen:
            raise ValueError("Duplicate subscription")
        seen.add(key)
        cur, cost = currency(r["currency"]), amount(r["amount"])
        freq, due = r["frequency"].strip().lower(), day(r["next_due"])
        if freq not in rates:
            raise ValueError("Frequency must be weekly, monthly or annual")
        totals[cur] += cost*rates[freq]
        days=(due-today).days
        if days <= 30:
            items.append(dict(subscription=r["subscription"], next_due=due.isoformat(),
                              days_until=days, amount=money(cost), currency=cur,
                              status="overdue_check_date" if days<0 else "upcoming"))
    return dict(renewals=sorted(items,key=lambda x:(x["days_until"],x["subscription"])),
                estimated_monthly_cost={c:money(v) for c,v in sorted(totals.items())})

def habits(rows, today):
    done=defaultdict(set)
    for r in rows:
        required(r,["habit","date","completed"])
        habit, d, value=r["habit"].strip(),day(r["date"]),r["completed"].strip().lower()
        if value not in ("yes","no"):
            raise ValueError("completed must be yes or no")
        done[habit]
        if value=="yes" and d<=today:
            done[habit].add(d)
    results=[]
    for habit, dates in sorted(done.items()):
        current=0
        while today-timedelta(days=current) in dates:
            current+=1
        longest=run=0; prev=None
        for d in sorted(dates):
            run=run+1 if prev and d-prev==timedelta(days=1) else 1
            longest=max(longest,run); prev=d
        week=sum(today-timedelta(days=i) in dates for i in range(7))
        results.append(dict(habit=habit,last_7_days=week,current_streak=current,longest_streak=longest))
    return dict(habits=results)

def tasks(rows, today):
    order={"high":0,"medium":1,"low":2}; output=[]; seen=set()
    for r in rows:
        required(r,["task_id","task","due","priority","status"])
        key=r["task_id"].strip()
        if key in seen:
            raise ValueError("Duplicate task_id")
        seen.add(key)
        priority,status=r["priority"].strip().lower(),r["status"].strip().lower()
        if priority not in order or status not in ("open","done"):
            raise ValueError("Use high/medium/low priority and open/done status")
        due=day(r["due"]); days=(due-today).days
        if status=="open" and days<=7:
            output.append(dict(task_id=key,task=r["task"],due=due.isoformat(),days_until=days,
                               priority=priority,overdue=days<0))
    output.sort(key=lambda x:(not x["overdue"],order[x["priority"]],x["days_until"],x["task_id"]))
    return dict(action_queue=output)

def expenses(rows, today):
    totals, categories, candidates = defaultdict(Decimal), defaultdict(Decimal), defaultdict(list)
    for i,r in enumerate(rows,start=2):
        required(r, ["date","merchant","category","amount","currency"])
        d, cur, cost = day(r["date"]),currency(r["currency"]),amount(r["amount"])
        if (d.year,d.month)!=(today.year,today.month) or d>today:
            continue
        cat=r["category"].strip().casefold()
        totals[cur]+=cost; categories[(cur,cat)]+=cost
        key=(d.isoformat(),r["merchant"].strip().casefold(),cur,money(cost))
        candidates[key].append(i)
    return dict(month=today.strftime("%Y-%m"), totals={c:money(v) for c,v in sorted(totals.items())},
                categories=[dict(currency=c,category=k,total=money(v)) for (c,k),v in sorted(categories.items())],
                possible_duplicate_records=[dict(records=ns) for ns in candidates.values() if len(ns)>1])

REPORTS={"invoices":invoices,"renewals":renewals,"habits":habits,"tasks":tasks,"expenses":expenses}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", choices=REPORTS)
    parser.add_argument("csv_file", help="Path to a local UTF-8 CSV")
    parser.add_argument("--today", default=date.today().isoformat(), help="As-of date YYYY-MM-DD")
    args=parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as source:
            reader=csv.DictReader(source)
            if not reader.fieldnames or len(set(reader.fieldnames))!=len(reader.fieldnames):
                raise ValueError("Missing or duplicate CSV headers")
            rows=list(reader)
            if any(None in r or None in r.values() for r in rows):
                raise ValueError("Malformed CSV row (wrong number of columns)")
        result=REPORTS[args.report](rows,day(args.today))
        print(json.dumps(result,indent=2,ensure_ascii=True))
    except (ValueError, OSError, csv.Error) as exc:
        parser.exit(2, "Error: "+str(exc)+"\n")

if __name__=="__main__":
    main()
