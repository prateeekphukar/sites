#!/usr/bin/env python3
"""Peedeefff Mini Automations 03 — offline, read-only report commands."""
import argparse,csv,hashlib,json,os,re
from collections import defaultdict
from datetime import date,datetime,time,timedelta,timezone
from decimal import Decimal,InvalidOperation
from pathlib import Path
from urllib.parse import urlsplit,unquote

MAX_BYTES=2_000_000

def day(value):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}",value):
        raise ValueError("Use ISO dates YYYY-MM-DD")
    return date.fromisoformat(value)

def csv_input(filename,fields):
    with open(filename,encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f,strict=True)
        if not reader.fieldnames or len(reader.fieldnames)!=len(set(reader.fieldnames)) or not set(fields)<=set(reader.fieldnames):
            raise ValueError("Missing or duplicate CSV headers: "+", ".join(fields))
        rows=list(reader)
        if any(None in r or None in r.values() for r in rows):
            raise ValueError("Malformed CSV record")
        if any(not all(r[k].strip() for k in fields) for r in rows):
            raise ValueError("Empty required CSV field")
        return rows

def markdown_text(path):
    if path.is_symlink() or not path.is_file() or path.stat().st_size>MAX_BYTES:
        raise ValueError("Markdown file must be an ordinary non-symlink file <= 2MB")
    return path.read_text(encoding="utf-8-sig")

def markdown_root(folder):
    p=Path(folder).expanduser()
    if p.is_symlink() or not p.is_dir():
        raise ValueError("Provide an explicit ordinary directory, not a symlink")
    return p.resolve()

def noncode(lines):
    fence=None
    for i,line in enumerate(lines,1):
        m=re.match(r"^\s{0,3}(`{3,}|~{3,})",line)
        if m:
            mark=m.group(1)
            if fence is None: fence=mark
            elif mark[0]==fence[0] and len(mark)>=len(fence): fence=None
            continue
        if fence is None and not line.startswith(("    ","\t")):
            yield i,re.sub(r"`+[^`]*`+","",line)

# Common inline links; not a full CommonMark parser, and does not check reference links.
LINK=re.compile(r"!?\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s()]+))(?:\s+\"[^\"]*\")?\s*\)")

def links(folder,limit=10000):
    if not 1<=limit<=100000: raise ValueError("Entry limit must be 1–100000")
    root=markdown_root(folder); reports=[]; count=checks=entries=0
    for current,dirs,files in os.walk(root,followlinks=False):
        p=Path(current)
        entries+=len(dirs)+len(files)
        if entries>limit:raise ValueError("Entry limit exceeded; narrow folder")
        dirs[:]=sorted(d for d in dirs if not d.startswith(".") and not (p/d).is_symlink())
        for filename in sorted(files):
            path=p/filename
            if filename.startswith(".") or path.is_symlink() or path.suffix.lower()!=".md":
                continue
            count+=1
            for num,line in noncode(markdown_text(path).splitlines()):
                for m in LINK.finditer(line):
                    raw=m.group(1) or m.group(2)
                    try: parts=urlsplit(raw)
                    except ValueError: continue
                    if parts.scheme or parts.netloc or not parts.path:continue
                    target=unquote(parts.path)
                    checks+=1
                    status=None
                    if target.startswith(("/", "\\")) or "\\" in target or any(ord(c)<32 for c in target):
                        status="absolute_or_invalid"
                    else:
                        candidate=Path(os.path.normpath(path.parent/target))
                        if not candidate.is_relative_to(root):
                            status="outside_root"
                        else:
                            relative=candidate.relative_to(root); cursor=root
                            for component in relative.parts:
                                cursor=cursor/component
                                if component.startswith(".") or cursor.is_symlink():
                                    status="hidden_or_symlink_target";break
                            if status is None and not candidate.exists():
                                status="missing"
                    if status: reports.append(dict(note=path.relative_to(root).as_posix(),line=num,target=raw,status=status))
    return dict(markdown_files=count,relative_links_checked=checks,issues=reports)

def utc(value):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z",value):
        raise ValueError("Use UTC timestamps YYYY-MM-DDTHH:MM:SSZ")
    return datetime.strptime(value,"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)

def utc_ics(dt):
    return dt.strftime("%Y%m%dT%H%M%SZ")

def ics_text(value):
    if any((ord(c)<32 and c not in "\r\n\t") or ord(c)==127 for c in value):
        raise ValueError("Calendar text contains unsupported control characters")
    return value.replace("\\","\\\\").replace("\r\n","\n").replace("\r","\n").replace("\n","\\n").replace(",","\\,").replace(";","\\;").replace("\t"," ")

def fold(line):
    # RFC 5545: output at most 75 octets per physical line; preserve UTF-8 boundaries.
    lines=[]; current=""
    for char in line:
        if len((current+char).encode("utf-8"))>75:
            lines.append(current);current=" "
        current+=char
    lines.append(current);return "\r\n".join(lines)

def calendar_ics(rows,stamp):
    lines=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Peedeefff//Local CSV Events//EN","CALSCALE:GREGORIAN"];seen=set()
    for r in rows:
        eid=r["event_id"].strip()
        if eid in seen:raise ValueError("Duplicate event ID")
        seen.add(eid)
        start,end=utc(r["start_utc"]),utc(r["end_utc"])
        if end<=start:raise ValueError("Event end must follow start")
        uid=hashlib.sha256(eid.encode("utf-8")).hexdigest()+"@peedeefff.local"
        lines.extend(["BEGIN:VEVENT","UID:"+uid,"DTSTAMP:"+utc_ics(stamp),"DTSTART:"+utc_ics(start),
                      "DTEND:"+utc_ics(end),"SUMMARY:"+ics_text(r["summary"])])
        if r.get("description","").strip():lines.append("DESCRIPTION:"+ics_text(r["description"]))
        lines.append("END:VEVENT")
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(line) for line in lines)+"\r\n"

def price(value):
    try:
        v=Decimal(value)
        if not v.is_finite() or v<=0 or v!=v.quantize(Decimal("0.01")):raise ValueError("Positive amount, up to two decimals")
        return v
    except (InvalidOperation,TypeError): raise ValueError("Invalid amount") from None

def reconciliation(receipts,statements):
    groups=[defaultdict(list),defaultdict(list)]
    for index,(rows,id_key) in enumerate(((receipts,"receipt_id"),(statements,"transaction_id"))):
        ids=set()
        for r in rows:
            eid=r[id_key].strip()
            if eid in ids:raise ValueError("Duplicate identifier: "+id_key)
            ids.add(eid)
            currency=r["currency"].strip().upper()
            if not re.fullmatch(r"[A-Z]{3}",currency):raise ValueError("Use three-letter currency code")
            key=(day(r["date"]).isoformat(),currency,price(r["amount"]))
            groups[index][key].append(eid)
    exact=[]; ambiguous=[]; missing_receipts=[]; missing_transactions=[]
    for d,c,v in sorted(set(groups[0])|set(groups[1])):
        r,t=groups[0][(d,c,v)],groups[1][(d,c,v)]
        common=dict(date=d,currency=c,amount=format(v,".2f"))
        if len(r)==len(t)==1:exact.append(dict(common,receipt_id=r[0],transaction_id=t[0]))
        elif r and t:ambiguous.append(dict(common,receipt_ids=sorted(r),transaction_ids=sorted(t)))
        elif r:missing_transactions.append(dict(common,receipt_ids=sorted(r)))
        else:missing_receipts.append(dict(common,transaction_ids=sorted(t)))
    return dict(exact_candidates=exact,ambiguous=ambiguous,receipts_without_match=missing_transactions,
                transactions_without_match=missing_receipts,receipts_checked=len(receipts),transactions_checked=len(statements))

def whole(value):
    if not re.fullmatch(r"[0-9]{1,12}",value):raise ValueError("Quantity must be a nonnegative whole number (up to 12 digits)")
    return int(value)

def backlog(rows,today):
    seen=set(); output=[]; totals=defaultdict(int)
    for r in rows:
        key=(r["order_id"].strip(),r["sku"].strip())
        if key in seen:raise ValueError("Duplicate order/SKU; combine the quantities")
        seen.add(key)
        ordered,shipped=whole(r["ordered_units"]),whole(r["shipped_units"])
        if shipped>ordered:raise ValueError("Shipped amount exceeds ordered")
        due=day(r["due"]); qty=ordered-shipped
        if qty:
            totals[key[1]]+=qty
            output.append(dict(order_id=key[0],sku=key[1],due=due.isoformat(),remaining_units=qty,
                               days_until_due=(due-today).days,overdue=due<today))
    return dict(backlog=sorted(output,key=lambda x:(x["due"],x["order_id"],x["sku"])),
                remaining_by_sku=dict(sorted(totals.items())),line_items_checked=len(seen))

def frontmatter(lines):
    if not lines or lines[0].strip()!="---":return None,lines
    try:end=next(i for i in range(1,len(lines)) if lines[i].strip()=="---")
    except StopIteration:raise ValueError("Unclosed frontmatter")
    dates=[m.group(1) for line in lines[1:end] if (m:=re.fullmatch(r"date:\s*(\d{4}-\d{2}-\d{2})\s*",line))]
    if len(dates)>1:raise ValueError("Duplicate frontmatter date")
    return day(dates[0]) if dates else None,lines[end+1:]

def digest(paths,today):
    if len(paths)>100:raise ValueError("Use at most 100 explicit Markdown files")
    first=today-timedelta(days=6)
    skipped=[]; notes=[]; seen=set()
    for name in paths:
        p=Path(name).expanduser()
        if p.suffix.lower()!=".md" or any(part.startswith(".") and part not in (".","..") for part in p.parts):
            raise ValueError("Provide ordinary non-hidden .md files")
        if p.is_symlink():raise ValueError("Symlink notes are not supported")
        p=p.resolve()
        if any(part.startswith(".") for part in p.parts):raise ValueError("Hidden paths not supported")
        if p in seen:raise ValueError("Duplicate note path")
        seen.add(p)
        d,content=frontmatter(markdown_text(p).splitlines())
        if d is None or not first<=d<=today:
            skipped.append(dict(note=p.name,reason="missing_date" if d is None else "outside_week"));continue
        count=done=words=0
        for _,line in noncode(content):
            words+=len(re.findall(r"\b[\w'-]+\b",line))
            m=re.match(r"^\s*[-*+]\s+\[([ xX])\]\s+",line)
            if m:
                count+=1;done+=m.group(1).lower()=="x"
        notes.append(dict(note=p.name,date=d.isoformat(),open_tasks=count-done,done_tasks=done,approx_words=words))
    notes.sort(key=lambda x:(x["date"],x["note"]))
    return dict(from_date=first.isoformat(),through_date=today.isoformat(),notes=notes,skipped=skipped,
                totals={k:sum(n[k] for n in notes) for k in ("open_tasks","done_tasks","approx_words")})

FIELDS={"calendar":["event_id","start_utc","end_utc","summary"],
        "receipts":["receipt_id","date","amount","currency"],
        "statements":["transaction_id","date","amount","currency"],
        "backlog":["order_id","sku","ordered_units","shipped_units","due"]}
def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest="cmd",required=True)
    c=sub.add_parser("links");c.add_argument("folder");c.add_argument("--limit",type=int,default=10000)
    c=sub.add_parser("calendar");c.add_argument("csv_file");c.add_argument("--stamp")
    c=sub.add_parser("reconcile");c.add_argument("receipt_csv");c.add_argument("statement_csv")
    c=sub.add_parser("backlog");c.add_argument("csv_file");c.add_argument("--today",default=date.today().isoformat())
    c=sub.add_parser("digest");c.add_argument("notes",nargs="+");c.add_argument("--today",default=date.today().isoformat())
    a=p.parse_args()
    try:
        if a.cmd=="calendar":
            stamp=utc(a.stamp) if a.stamp else datetime.now(timezone.utc)
            data=calendar_ics(csv_input(a.csv_file,FIELDS["calendar"]),stamp)
            import sys
            sys.stdout.buffer.write(data.encode("utf-8"))
            return
        if a.cmd=="links":result=links(a.folder,a.limit)
        elif a.cmd=="reconcile":result=reconciliation(csv_input(a.receipt_csv,FIELDS["receipts"]),csv_input(a.statement_csv,FIELDS["statements"]))
        elif a.cmd=="backlog":result=backlog(csv_input(a.csv_file,FIELDS["backlog"]),day(a.today))
        else:result=digest(a.notes,day(a.today))
        print(json.dumps(result,indent=2,ensure_ascii=True))
    except (OSError,ValueError,csv.Error) as exc:p.exit(2,"Error: "+str(exc)+"\n")
if __name__=="__main__":main()
