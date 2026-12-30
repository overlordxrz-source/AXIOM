#!/usr/bin/env python3
"""Prediction ledger: write the odds down before the run, score them after, see whether they hold up.

  predict.py add "claim" 0.7 [--kill "result that would stop me"] [--by opus-5.6]
  predict.py score ID yes|no|void [--note "what happened"]     void: the run never happened
  predict.py open      predictions still waiting for a score
  predict.py report    Brier score and a table of stated odds against what happened

The ledger is append-only. Scoring an ID twice keeps both lines; the later one counts.
"""
import argparse
import fcntl
import json
import os
import sys
import time
from pathlib import Path

LEDGER = Path(os.environ.get("PREDICTION_LEDGER", "~/.agents/ledger/predictions.jsonl")).expanduser()
ENOUGH = 20  # below this many scored predictions the table is anecdote, and the report says so


def probability(text):
    value = float(text[:-1]) / 100 if text.endswith("%") else float(text)
    if not 0 < value < 1:
        raise argparse.ArgumentTypeError("use a number between 0 and 1, or a percentage such as 70%")
    return value


def load(handle):
    handle.seek(0)
    claims = {}
    for line in handle:
        if not line.strip():
            continue
        row = json.loads(line)
        if row["type"] == "add":
            claims[row["id"]] = row
        elif row["id"] in claims:
            claims[row["id"]].update(hit=row["hit"], outcome=row.get("note", ""))
    return claims


def append(handle, row):
    row["when"] = time.strftime("%Y-%m-%d %H:%M")
    handle.seek(0, os.SEEK_END)
    handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def brier(rows):
    return sum((r["p"] - r["hit"]) ** 2 for r in rows) / len(rows)


def report(claims):
    scored = [c for c in claims.values() if c.get("hit") is not None]
    waiting = sum("hit" not in c for c in claims.values())
    print(f"{len(scored)} scored, {waiting} open, {len(claims) - len(scored) - waiting} void")
    if not scored:
        return
    rate = sum(c["hit"] for c in scored) / len(scored)
    print(f"Brier score {brier(scored):.3f}  (0 is perfect; always saying 50% gets 0.250; always saying {rate:.0%}, "
          f"the share that came true, gets {rate * (1 - rate):.3f})")
    print("\n  stated odds   count   average stated   came true")
    for low in range(0, 100, 20):
        rows = [c for c in scored if low <= c["p"] * 100 < low + 20]
        if rows:
            stated = sum(c["p"] for c in rows) / len(rows)
            actual = sum(c["hit"] for c in rows) / len(rows)
            print(f"  {low:3d}-{low + 20:3d}%   {len(rows):7d}   {stated:14.0%}   {actual:9.0%}")
    names = sorted({c["by"] for c in scored})
    if len(names) > 1:
        print()
        for name in names:
            rows = [c for c in scored if c["by"] == name]
            print(f"  {name}: Brier {brier(rows):.3f} over {len(rows)}")
    if len(scored) < ENOUGH:
        print(f"\nToo few to judge: {ENOUGH - len(scored)} more scored predictions before this table means much.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("claim")
    add.add_argument("p", type=probability)
    add.add_argument("--kill", default="")
    add.add_argument("--by", default="unnamed")
    score = sub.add_parser("score")
    score.add_argument("id", type=int)
    score.add_argument("result", choices=["yes", "no", "void"])
    score.add_argument("--note", default="")
    sub.add_parser("open")
    sub.add_parser("report")
    args = parser.parse_args()

    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with open(LEDGER, "a+", encoding="utf-8") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)  # two sessions may write at once
        claims = load(handle)
        if args.command == "add":
            new = max(claims, default=0) + 1
            append(handle, {"type": "add", "id": new, "p": args.p, "claim": args.claim, "kill": args.kill,
                            "by": args.by, "project": os.getcwd()})
            print(f"#{new} logged at {args.p:.0%}: {args.claim}")
        elif args.command == "score":
            if args.id not in claims:
                sys.exit(f"no prediction #{args.id}")
            hit = {"yes": True, "no": False, "void": None}[args.result]
            append(handle, {"type": "score", "id": args.id, "hit": hit, "note": args.note})
            print(f"#{args.id} said {claims[args.id]['p']:.0%}, came true: {args.result}")
        elif args.command == "open":
            for c in claims.values():
                if "hit" not in c:
                    print(f"#{c['id']}  {c['p']:.0%}  {c['when']}  {c['claim']}  [{c['project']}]")
        else:
            report(claims)


if __name__ == "__main__":
    main()
