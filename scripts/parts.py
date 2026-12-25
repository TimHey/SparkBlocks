#!/usr/bin/env python3
"""Inventory lookup and build checker.

  python3 scripts/parts.py list [word]          what we have
  python3 scripts/parts.py check <parts.csv>    does a build fit what we have
"""
import csv, sys
from collections import Counter
from pathlib import Path

INV = Path(__file__).resolve().parent.parent / "inventory"

def rows(p):
    with open(p, newline="") as f:
        return list(csv.DictReader(f))

def inventory():
    owned = {k["kit"]: int(k["qty_owned"]) for k in rows(INV / "kits.csv")}
    have, info = Counter(), {}
    for name in ("electronics.csv", "bricks.csv"):
        for r in rows(INV / name):
            n = int(r["qty"]) * owned[r["kit"]]
            if n:
                have[r["part_id"]] += n
                info.setdefault(r["part_id"], r)
    for r in rows(INV / "extras.csv"):
        have[r["part_id"]] += int(r["qty"])
        info.setdefault(r["part_id"], r)
    return have, info

def check(path):
    have, info = inventory()
    need = Counter()
    for r in rows(path):
        need[r["part_id"]] += int(r["qty"])
    errors, warnings = [], []
    if not need:
        errors.append("parts list is empty")
    for pid, n in need.items():
        if n <= 0:
            errors.append(f"{pid}: qty must be positive")
        elif pid not in have:
            errors.append(f"{pid}: not in our inventory")
        elif n > have[pid]:
            errors.append(f"{pid}: need {n}, have {have[pid]}")
        elif "DISPUTED" in info[pid].get("notes", ""):
            warnings.append(f"{pid}: {info[pid]['notes']}")
    if need["battery"] + need["usb-power"] > 1:
        errors.append("more than one power block: never combine them in one circuit")
    if need["speaker"] and not need["siren-ic"]:
        errors.append("speaker needs siren-ic to make sound")
    if need["remote-block"] and not need["remote"]:
        errors.append("remote-block needs remote")
    return errors, warnings, sum(need.values())

def main(a):
    if a[:1] == ["list"] and len(a) <= 2:
        have, info = inventory()
        for pid in sorted(have):
            line = f"{have[pid]:>3}  {pid:<28} {info[pid]['name']}  {info[pid].get('notes') or ''}".rstrip()
            if len(a) == 1 or a[1].lower() in line.lower():
                print(line)
        return 0
    if a[:1] == ["check"] and len(a) == 2:
        errors, warnings, total = check(a[1])
        for w in warnings: print("WARN ", w)
        for e in errors: print("FAIL ", e)
        if not errors: print(f"OK    {total} parts, all in stock")
        return 1 if errors else 0
    print(__doc__)
    return 2

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
