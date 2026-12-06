"""Build a one-page weekly business review from OKR and action data.

Usage: python wbr.py data/okrs.csv data/actions.csv 2026-03-13
Status rule: 90% or more of target is Green, 70 to 89% Amber, below 70% Red.
For metrics where lower is better (unit ends with "(lower is better)")
the ratio is target divided by actual.
"""
import csv
import sys
from datetime import date


def load(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def day(s):
    y, m, d = (int(x) for x in s.split("-"))
    return date(y, m, d)


def progress(row):
    target, actual = float(row["target"]), float(row["actual"])
    if "lower is better" in row["unit"]:
        return target / actual if actual else 0.0
    return actual / target if target else 0.0


def rag(p):
    return "Green" if p >= 0.9 else "Amber" if p >= 0.7 else "Red"


def build(okrs, actions, today):
    out = [f"# Weekly business review, week of {today.isoformat()} (sample data)", ""]
    reds = []
    current = None
    for r in okrs:
        if r["objective"] != current:
            current = r["objective"]
            out += ["", f"## {current}", "", "| Key result | Target | Actual | Progress | Status |", "|---|---|---|---|---|"]
        p = progress(r)
        status = rag(p)
        if status != "Green":
            reds.append((status, r, p))
        out.append(f"| {r['key_result']} | {r['target']} | {r['actual']} | {p:.0%} | {status} |")
    out += ["", "## Needs attention", ""]
    out += [f"- {s}: {r['key_result']} at {p:.0%} of target, owner {r['owner']}"
            for s, r, p in sorted(reds, key=lambda x: x[2])] or ["- nothing off track"]
    overdue = [a for a in actions if a["status"] != "Done" and day(a["due"]) < today]
    due_week = [a for a in actions if a["status"] != "Done"
                and 0 <= (day(a["due"]) - today).days <= 7]
    out += ["", "## Overdue actions", ""]
    out += [f"- {a['id']} {a['action']} (owner {a['owner']}, due {a['due']})" for a in overdue] or ["- none"]
    out += ["", "## Due in the next 7 days", ""]
    out += [f"- {a['id']} {a['action']} (owner {a['owner']}, due {a['due']})" for a in due_week] or ["- none"]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    print(build(load(sys.argv[1]), load(sys.argv[2]), day(sys.argv[3])))
