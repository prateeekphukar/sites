#!/usr/bin/env python3
"""Peedeefff Mini Automations batch 02. Read-only audits and CSV processing."""
import argparse
import csv
import json
import os
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

def csv_rows(source):
    reader=csv.reader(source, strict=True)
    header=next(reader,None)
    if not header:
        raise ValueError("CSV is empty or has no headers")
    if any(not v.strip() for v in header) or len(set(header))!=len(header):
        raise ValueError("Blank or duplicate CSV headers")
    for number,row in enumerate(reader,2):
        if len(row)!=len(header):
            raise ValueError(f"Record {number} has wrong number of fields")
        yield dict(zip(header,row))

def require(row, keys):
    if any(not row.get(k,"").strip() for k in keys):
        raise ValueError("Required fields: "+", ".join(keys))

def whole(value, max_value=10**12):
    if not isinstance(value,str) or not re.fullmatch(r"[0-9]+",value) or len(value)>13:
        raise ValueError("Expected a nonnegative whole number")
    number=int(value)
    if number>max_value:
        raise ValueError("Whole number out of range")
    return number

def audit_csv(source, required):
    reader=csv.reader(source,strict=True)
    header=next(reader,[])
    counts=Counter(header)
    absent=[k for k in required if k not in header]
    duplicate=sorted(k for k,n in counts.items() if n>1)
    empty_headers=[i+1 for i,k in enumerate(header) if not k.strip()]
    extra=[k for k in header if k not in required]
    widths, malformed, blanks=Counter(),[],Counter()
    total=0
    for number,row in enumerate(reader,2):
        total+=1
        widths[str(len(row))]+=1
        if len(row)!=len(header):
            if len(malformed)<100:
                malformed.append(number)
            continue
        for index,cell in enumerate(row):
            if not cell.strip():
                blanks[str(index+1)]+=1
    invalid_widths=sum(n for width,n in widths.items() if int(width)!=len(header))
    return dict(status="issues" if absent or duplicate or empty_headers or invalid_widths or not header else "ok",
                headers=header,record_count=total,missing_required=absent,additional_headers=extra,
                duplicate_headers=duplicate,blank_header_columns=empty_headers,
                malformed_records=invalid_widths,first_100_malformed_record_numbers=malformed,
                blank_cells_by_column_number=dict(blanks),width_histogram=dict(widths))

def filenames(directory, recursive=False, limit=10000):
    root=Path(directory).expanduser()
    if root.is_symlink() or not root.is_dir():
        raise ValueError("Provide an explicit existing non-symlink folder")
    root=root.resolve()
    groups=defaultdict(list)
    queue=[root]; count=0; files=0; skipped=0
    while queue:
        folder=queue.pop()
        with os.scandir(folder) as entries:
            for entry in entries:
                count+=1
                if count>limit:
                    raise ValueError("Entry limit exceeded; narrow the folder or raise --limit")
                if entry.name.startswith(".") or entry.is_symlink():
                    skipped+=1; continue
                path=Path(entry.path)
                if not path.resolve().is_relative_to(root):
                    skipped+=1; continue
                if entry.is_dir(follow_symlinks=False):
                    if recursive: queue.append(path)
                elif entry.is_file(follow_symlinks=False):
                    files+=1
                    groups[entry.name.casefold()].append(path.relative_to(root).as_posix())
    return dict(recursive=recursive,files_checked=files,hidden_or_symlink_entries_skipped=skipped,
                possible_duplicate_names=[dict(normalized_name=k,paths=sorted(v))
                    for k,v in sorted(groups.items()) if len(v)>1])

def stock(rows):
    report=[]; seen=set()
    fields=["sku","item","on_hand","reserved","on_order","reorder_level","target"]
    for r in rows:
        require(r,fields)
        sku=r["sku"].strip()
        if sku in seen: raise ValueError("Duplicate SKU")
        seen.add(sku)
        hand,reserved,ordered,threshold,target=(whole(r[k]) for k in fields[2:])
        if target<threshold:
            raise ValueError("Target must be at least reorder level")
        available=hand-reserved+ordered
        if available<=threshold:
            report.append(dict(sku=sku,item=r["item"],projected_available=available,
                               immediate_available=hand-reserved,reorder_level=threshold,
                               target=target,suggested_units=max(0,target-available)))
    report.sort(key=lambda x:(x["projected_available"],x["sku"]))
    return dict(reorder_review=report,skus_checked=len(seen))

def utm(rows):
    output=[]
    fields=("utm_source","utm_medium","utm_campaign","utm_term","utm_content")
    for r in rows:
        require(r,["url",*fields[:3]])
        url=r["url"].strip()
        if any(c.isspace() or ord(c)<32 or ord(c)==127 for c in url):
            raise ValueError("URLs must not contain spaces or controls; percent-encode spaces")
        try:
            parts=urlsplit(url)
            if parts.scheme.lower() not in ("http","https") or not parts.hostname or parts.username is not None or parts.password is not None:
                raise ValueError("Only http/https URLs with a host and no credentials")
            if "\\" in parts.netloc:
                raise ValueError("Backslashes not allowed in URL host")
            _=parts.port
            params=[(k,v) for k,v in parse_qsl(parts.query,keep_blank_values=True,max_num_fields=200)
                    if k.lower() not in fields]
        except ValueError:
            raise ValueError("Invalid HTTP(S) URL or query") from None
        params += [(k,r.get(k,"").strip()) for k in fields if r.get(k,"").strip()]
        new=urlunsplit((parts.scheme,parts.netloc,parts.path,urlencode(params),parts.fragment))
        output.append(dict(url=new))
    return dict(links=output)

def timesheets(rows, increment=15):
    if not 1<=increment<=60:
        raise ValueError("Rounding increment must be 1–60 integer minutes")
    grouped=defaultdict(lambda:[0,0])
    entries=[]; seen=set()
    for r in rows:
        require(r,["entry_id","worker","date","minutes"])
        eid,w=r["entry_id"].strip(),r["worker"].strip()
        if eid in seen: raise ValueError("Duplicate entry_id")
        seen.add(eid)
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}",r["date"]):
            raise ValueError("Use ISO dates YYYY-MM-DD")
        d=date.fromisoformat(r["date"])
        exact=whole(r["minutes"],1440)
        rounded=((2*exact+increment)//(2*increment))*increment
        grouped[w][0]+=exact; grouped[w][1]+=rounded
        entries.append(dict(entry_id=eid,worker=w,date=d.isoformat(),exact_minutes=exact,
                            rounded_minutes=rounded,delta_minutes=rounded-exact))
    return dict(increment_minutes=increment,entries=entries,
                per_worker=[dict(worker=w,exact_minutes=v[0],rounded_minutes=v[1],
                                 delta_minutes=v[1]-v[0]) for w,v in sorted(grouped.items())])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="report",required=True)
    a=sub.add_parser("schema"); a.add_argument("csv_file"); a.add_argument("--required",required=True)
    f=sub.add_parser("filenames");f.add_argument("directory");f.add_argument("--recursive",action="store_true");f.add_argument("--limit",type=int,default=10000)
    for name in ("stock","utm","timesheets"):
        p=sub.add_parser(name); p.add_argument("csv_file")
        if name=="timesheets":p.add_argument("--increment",type=int,default=15)
    args=parser.parse_args()
    try:
        if args.report=="filenames":
            if not 1<=args.limit<=100000:
                raise ValueError("--limit must be between 1 and 100000")
            result=filenames(args.directory,args.recursive,args.limit)
        else:
            with open(args.csv_file,encoding="utf-8-sig",newline="") as source:
                if args.report=="schema":
                    required=[v.strip() for v in args.required.split(",")]
                    if not all(required) or len(set(required))!=len(required):
                        raise ValueError("Provide distinct comma-separated column names")
                    result=audit_csv(source,required)
                else:
                    rows=list(csv_rows(source))
                    if args.report=="stock":result=stock(rows)
                    elif args.report=="utm":result=utm(rows)
                    else:result=timesheets(rows,args.increment)
        print(json.dumps(result,indent=2,ensure_ascii=True))
    except (OSError,ValueError,csv.Error) as exc:
        parser.exit(2,"Error: "+str(exc)+"\n")

if __name__=="__main__":
    main()
