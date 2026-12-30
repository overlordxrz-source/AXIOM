#!/usr/bin/env python3
"""Controls for predict.py. Run: python3 test_predict.py   (never touches the real ledger)"""
import json
import os
import random
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SCRIPT = str(Path(__file__).with_name("predict.py"))


def cli(ledger, *args):
    done = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True,
                          env={**os.environ, "PREDICTION_LEDGER": str(ledger)})
    return done.returncode, done.stdout + done.stderr


def ledger_with(path, stated, true_rate, n=400):
    rng = random.Random(3)
    rows = []
    for i in range(1, n + 1):
        rows.append({"type": "add", "id": i, "p": stated, "claim": "x", "by": "m", "project": "/", "when": ""})
        rows.append({"type": "score", "id": i, "hit": rng.random() < true_rate})
    path.write_text("\n".join(map(json.dumps, rows)))
    return cli(path, "report")[1]


def main():
    facts = {}
    with tempfile.TemporaryDirectory() as folder:
        book = Path(folder) / "new" / "ledger.jsonl"
        facts["first prediction creates the ledger"] = "#1 logged at 70%" in cli(book, "add", "a", "0.7")[1]
        facts["percentages are accepted"] = "#2 logged at 35%" in cli(book, "add", "b", "35%")[1]
        facts["0, 1 and words are refused"] = all(cli(book, "add", "c", p)[0] for p in ("0", "1", "likely"))
        facts["an unknown id is refused"] = cli(book, "score", "99", "yes")[0] != 0
        cli(book, "score", "1", "yes")
        cli(book, "score", "2", "void", "--note", "never ran")
        facts["a void prediction is closed and not counted"] = "1 scored, 0 open, 1 void" in cli(book, "report")[1]
        before = book.read_text()
        cli(book, "score", "1", "no")
        facts["a second score is appended, not overwritten"] = book.read_text().startswith(before)
        facts["the later score counts"] = "Brier score 0.490" in cli(book, "report")[1]
        with ThreadPoolExecutor(12) as pool:
            list(pool.map(lambda i: cli(book, "add", f"p{i}", "0.5"), range(36)))
        ids = [r["id"] for r in map(json.loads, book.read_text().splitlines()) if r["type"] == "add"]
        facts["36 predictions logged at once get 36 different ids"] = sorted(ids) == list(range(1, 39))
        honest = ledger_with(Path(folder) / "honest.jsonl", 0.8, 0.8)
        boastful = ledger_with(Path(folder) / "boastful.jsonl", 0.8, 0.5)
        shown = lambda text: int(text.split("80-100%")[1].split("%")[1].strip().split()[-1])
        facts["honest odds look honest"] = abs(shown(honest) - 80) <= 5
        facts["overconfident odds are exposed"] = abs(shown(boastful) - 50) <= 7
    for name, true in facts.items():
        if not true:
            print("WRONG ", name)
    print(f"{sum(facts.values())} of {len(facts)} facts hold")
    return not all(facts.values())


if __name__ == "__main__":
    sys.exit(main())
