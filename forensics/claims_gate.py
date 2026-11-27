#!/usr/bin/env python3
"""The claims gate: a lint over the registers, run before every commit.

It checks the record, not the mathematics.  Four checks:

1. Every row of the CLAIMS.md inventory carries exactly one known grade.
2. Every row graded A names a Lean declaration, and the Lean file it names exists.
   (Session 001 has no Lean, so any A row fails until one does.)
3. Every row graded N names a script under tools/ or forensics/, and that script
   exists in the repository; a row graded K names a script or says "by hand" and
   where the derivation is written.  A computation whose code is not here is not
   evidence (METHOD.md, G6).
4. No register says, unqualified, that Goldbach is proved.  A sentence containing
   a "proves/proof of Goldbach" phrase must also contain "conditional",
   "assum", "hypothes" or "claim" (lexical, so it catches carelessness, not intent).

Positive witness (G5): `--selftest` runs the gate on planted bad inputs, and each
plant must FAIL.  A gate whose plants pass is reported as broken (exit 2).

Usage:  python -I forensics/claims_gate.py            # gate the repository
        python -I forensics/claims_gate.py --selftest # plants must fail
Exit 0 clean, 1 on a finding, 2 if the selftest shows the gate is blind.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRADES = {"A", "R", "K", "N", "I", "U"}
REGISTERS = ["README.md", "METHOD.md", "SESSION.md", "CLAIMS.md", "PRICES.md",
             "FAILURES.md", "LEADS.md", "PAPER.md"]
OVERCLAIM = re.compile(r"(prove[sd]?|proof of|settles?|resolves?)\s+(the\s+)?(binary\s+)?goldbach", re.I)
QUALIFIER = re.compile(r"conditional|assum|hypothes|claim", re.I)
PATH = re.compile(r"`((?:tools|forensics|Goldbach)/[A-Za-z0-9_./-]+)`")


def claim_rows(text):
    """Rows of the inventory table: lines '| ... | grade |' after the '## Inventory' heading."""
    rows, on = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            on = line.strip().lower().startswith("## inventory")
            continue
        if on and line.startswith("|") and not re.match(r"^\|\s*-", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and cells[0].lower() in ("#", "id"):
                continue
            rows.append(cells)
    return rows


def check_claims(text, root):
    bad = []
    rows = claim_rows(text)
    if not rows:
        bad.append("CLAIMS: no inventory rows found (heading '## Inventory' missing?)")
    for cells in rows:
        grade = cells[-1].replace("*", "").strip()
        rid = cells[0]
        if grade not in GRADES:
            bad.append(f"CLAIMS {rid}: grade {grade!r} not in {sorted(GRADES)}")
            continue
        paths = PATH.findall(" ".join(cells))
        if grade == "A":
            lean = [p for p in paths if p.endswith(".lean")]
            if not lean or not all(os.path.exists(os.path.join(root, p)) for p in lean):
                bad.append(f"CLAIMS {rid}: grade A without an existing Lean file")
        if grade in ("K", "N"):
            scripts = [p for p in paths if p.endswith(".py") or p.endswith(".go")]
            by_hand = grade == "K" and "by hand" in " ".join(cells)
            if not scripts and not by_hand:
                bad.append(f"CLAIMS {rid}: grade {grade} names no script" + (" and is not marked 'by hand'" if grade == "K" else ""))
            for p in scripts:
                if not os.path.exists(os.path.join(root, p)):
                    bad.append(f"CLAIMS {rid}: script {p} not in the repository")
    return bad


def check_overclaim(name, text):
    bad = []
    for sent in re.split(r"(?<=[.!?])\s+|\n\n", text):
        if OVERCLAIM.search(sent) and not QUALIFIER.search(sent):
            bad.append(f"{name}: unqualified claim: {sent.strip()[:120]!r}")
    return bad


def gate(root):
    bad = []
    for name in REGISTERS:
        p = os.path.join(root, name)
        if not os.path.exists(p):
            bad.append(f"missing register {name}")
            continue
        text = open(p, encoding="utf-8").read()
        if name == "CLAIMS.md":
            bad += check_claims(text, root)
        bad += check_overclaim(name, text)
    return bad


def selftest():
    plants = {
        "unknown grade": ("## Inventory\n| C1 | x | Z |\n", None),
        "A without Lean": ("## Inventory\n| C1 | x | `Goldbach/Nope.lean` | A |\n", None),
        "N without script": ("## Inventory\n| C1 | x | numbers | N |\n", None),
        "N marked by hand": ("## Inventory\n| C1 | x | by hand | N |\n", None),
        "N with missing script": ("## Inventory\n| C1 | x | `tools/nope.py` | N |\n", None),
        "overclaim": (None, "This repository proves the Goldbach conjecture."),
    }
    blind = []
    for label, (claims, prose) in plants.items():
        found = check_claims(claims, ROOT) if claims else check_overclaim("plant", prose)
        print(f"plant {label!r}: {'caught' if found else 'MISSED'}")
        if not found:
            blind.append(label)
    good = check_overclaim("control", "Li and Liu give a conditional proof of Goldbach.")
    print(f"control (qualified sentence): {'flagged (BAD)' if good else 'passes'}")
    return blind or (["control"] if good else [])


def main():
    if "--selftest" in sys.argv:
        blind = selftest()
        if blind:
            print("GATE BLIND:", blind)
            sys.exit(2)
        print("selftest: every plant caught")
        return
    bad = gate(ROOT)
    for b in bad:
        print("FAIL", b)
    print(f"claims gate: {len(bad)} finding(s)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
