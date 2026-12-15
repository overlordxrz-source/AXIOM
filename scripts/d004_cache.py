"""Post-hoc D004 stress test on the same data. No refitting or new primary score."""
import json
from collections import Counter
from pathlib import Path

from experiments.d004 import generate, oracle
from axiom.transformations.rewrite7 import PAIRS, TERMS, evaluator, parse


def compile_cache(table):
    value = evaluator(table)
    plan = {}
    comparisons = 0
    for t in TERMS:
        entries = {}
        first = second = True
        for pair in PAIRS:
            answer = value(t, pair)
            entries[pair] = answer
            first &= answer == pair[0]
            second &= answer == pair[1]
            comparisons += 2
        plan[t] = 0 if first else 1 if second else entries
    return plan, value.reads, comparisons


def verify(plan, truth):
    for t in TERMS:
        action = plan[t]
        if [p[action] if isinstance(action, int) else action[p] for p in PAIRS] != truth[t]:
            return False
    return True


def main():
    source = Path(__file__).resolve().parents[1]/'results/D004/run.jsonl'
    rows = list(map(json.loads, source.read_text().splitlines()))
    if [r['seed'] for r in rows] != list(range(11400, 11448)):
        raise ValueError('grid')
    totals = Counter()
    for row in rows:
        data = generate(row['seed'])
        plan, setup, comparisons = compile_cache(parse(data))
        truth = oracle(data)
        if not verify(plan, truth) or setup != 980 or comparisons != 1568:
            raise ValueError('incorrect projection cache')
        bad = dict(plan)
        bad[TERMS[0]] = {p: (v+1) % 7 for p, v in zip(PAIRS, truth[TERMS[0]])}
        if verify(bad, truth):
            raise ValueError('mutant passed')
        reads = sum(isinstance(x, dict) for x in plan.values())
        a, b = row['costs']['mine']
        diff = a + 256*b - (setup + 256*reads)
        outcome = 'tie' if diff == 0 else 'cache' if diff > 0 else 'miner'
        totals[row['group'], outcome] += 1
        print(row['seed'], 'miner', a+256*b, 'cache+', setup+256*reads, 'winner', outcome)
    print(sorted(totals.items()))


if __name__ == '__main__':
    main()
