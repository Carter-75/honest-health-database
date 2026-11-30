#!/usr/bin/env python3
"""Reference checker for the Honest Health Database.
Usage: python3 check.py "olive oil" "sucrose" ...
Returns a verdict per name and an overall verdict.
Unlisted items return UNKNOWN, which means NOT APPROVED.
"""
import csv, json, pathlib, sys

DATA = pathlib.Path(__file__).parent / "data"
TABLES = ["foods.csv", "ingredients.csv", "products.csv"]

def row_name(r):
    if r.get("name"):
        return r["name"]
    if r.get("ingredient_name"):
        return r["ingredient_name"]
    if r.get("product_name"):
        brand = (r.get("brand") or "").strip()
        return (brand + " " + r["product_name"]).strip()
    return ""

def row_basis(r):
    return r.get("basis") or r.get("reason") or r.get("notes") or ""

def load():
    rows = {}
    for t in TABLES:
        for r in csv.DictReader(open(DATA / t)):
            n = row_name(r)
            if n:
                rows.setdefault(n.strip().lower(), {"name": n, "verdict": r["verdict"], "basis": row_basis(r)})
    return rows

def main():
    db = load()
    names = sys.argv[1:]
    if not names:
        print("usage: check.py <name> [name ...]")
        return 1
    results = []
    for n in names:
        r = db.get(n.strip().lower())
        if r:
            results.append({"name": r["name"], "verdict": r["verdict"], "basis": r["basis"]})
        else:
            results.append({"name": n, "verdict": "UNKNOWN", "basis": "Not in database. Not approved until checked and added."})
    verdicts = [r["verdict"] for r in results]
    if "BANNED" in verdicts:
        overall = "BANNED"
    elif "UNKNOWN" in verdicts:
        overall = "UNKNOWN_NOT_APPROVED"
    elif "CONDITIONAL" in verdicts:
        overall = "CONDITIONAL"
    else:
        overall = "APPROVED"
    print(json.dumps({"results": results, "overall": overall}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
