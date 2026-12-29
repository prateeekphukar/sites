#!/usr/bin/env python3
"""Compare ordered and received physical units by PO and line, not financial transactions."""
import argparse
import csv
import json
import sys


def units(value):
    if not value or not value.isascii() or not value.isdigit() or len(value) > 9 or int(value) == 0:
        raise ValueError("expected positive whole units")
    return int(value)


def read_csv(file, required):
    reader = csv.DictReader(file)
    if set(reader.fieldnames or []) != set(required) or len(reader.fieldnames or []) != len(required):
        raise ValueError("unexpected CSV headers")
    for row in reader:
        if None in row or any(v is None or not v.strip() for v in row.values()):
            raise ValueError("blank or malformed row")
        yield row


def reconcile(orders, receipts):
    index = {}
    for row in orders:
        key = (row["po_id"], row["line_id"])
        if key in index:
            raise ValueError("duplicate order line")
        index[key] = {"po_id": key[0], "line_id": key[1], "sku": row["sku"],
                      "ordered_units": units(row["ordered_units"]), "matched_received_units": 0}
    seen = set()
    exceptions = []
    for row in receipts:
        receipt = row["receipt_id"]
        if receipt in seen:
            raise ValueError("duplicate receipt ID")
        seen.add(receipt)
        count = units(row["received_units"])
        key = (row["po_id"], row["line_id"])
        reason = ("UNKNOWN_PO_LINE" if key not in index else
                  "SKU_MISMATCH" if row["sku"] != index[key]["sku"] else None)
        if reason:
            exceptions.append({"receipt_id": receipt, "po_id": key[0], "line_id":key[1],
                               "sku": row["sku"], "units": count, "reason": reason})
        else:
            index[key]["matched_received_units"] += count
    rows = []
    for key, item in sorted(index.items()):
        difference = item["ordered_units"] - item["matched_received_units"]
        rows.append(dict(item, outstanding_units=max(difference, 0), surplus_units=max(-difference, 0),
                         status="SHORT" if difference > 0 else "OVER" if difference < 0 else "MATCH"))
    return {"po_lines": rows, "unmatched_receipts": exceptions,
            "exception_receipt_count": len(exceptions), "short_lines": sum(r["status"]=="SHORT" for r in rows),
            "over_lines":sum(r["status"]=="OVER" for r in rows), "matched_lines":sum(r["status"]=="MATCH" for r in rows)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("purchase_orders")
    p.add_argument("receipts")
    args = p.parse_args()
    try:
        with open(args.purchase_orders, encoding="utf-8-sig", newline="") as a, open(args.receipts, encoding="utf-8-sig", newline="") as b:
            result = reconcile(read_csv(a, ("po_id","line_id","sku","ordered_units")),
                               read_csv(b, ("receipt_id","po_id","line_id","sku","received_units")))
        print(json.dumps(result, indent=2))
    except (OSError, UnicodeError, ValueError, csv.Error):
        print("Invalid input: check required columns, distinct IDs and positive unit quantities.", file=sys.stderr)
        return 2
    return 0


if __name__=="__main__":
    sys.exit(main())
