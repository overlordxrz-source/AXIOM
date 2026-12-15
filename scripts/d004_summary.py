"""D004 read counts. D002 figures are lower bounds."""
import json
from pathlib import Path
from statistics import median

rows = list(map(json.loads, (Path(__file__).resolve().parents[1]/'results/D004/run.jsonl').read_text().splitlines()))
if [r['seed'] for r in rows] != list(range(11400,11448)):
    raise ValueError('incomplete')


def cost(r, name, rounds=256):
    a, b = r['costs'][name]
    return a+b*rounds


def win(r):
    return cost(r,'mine') < min(cost(r,'hand'), cost(r,'cache'))


for g in range(6):
    subset = rows[8*g:8*g+8]
    print('group', g, 'wins', sum(map(win, subset)), 'D002 certified', sum(r['d002'] is not None for r in subset))
    for n in (1, 256):
        print(n, {k: median(cost(r,k,n) for r in subset) for k in subset[0]['costs']})
    print('example',subset[0]['rules'])
print('P1-P6 counts',sum(any(u in ('x','y') for u in r['rules'].values()) for r in rows[:32]),
      sum(bool(r['rejected']) for r in rows[32:40]),sum(not r['rules'] for r in rows[40:]),
      sum(cost(r,'mine') < cost(r,'raw') for r in rows[:32]),sum(map(win,rows[:32])),
      sum(r['d002'] is None and bool(r['rules']) for r in rows[24:32]))
