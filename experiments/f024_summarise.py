"""Summarise F024: sandwich check, saddle vs gain, A = M."""
import json, sys
from collections import Counter
for fam in sys.argv[1:]:
    R = [json.loads(l) for l in open(f'results/F024/{fam}.jsonl')]
    viol = sum(1 for r in R if not (r['M'] <= r['A'] <= r['N']))
    saddle_gain = sum(1 for r in R if r['M'] == r['N'] and r['A'] < r['N'])
    nosad = [r for r in R if r['M'] < r['N']]
    gain_given_nosad = sum(1 for r in nosad if r['A'] < r['N'])
    nogain = [r for r in R if r['A'] == r['N']]
    nogain_saddle = sum(1 for r in nogain if r['M'] == r['N'])
    AeqM = sum(1 for r in R if r['A'] == r['M']); gapcells = [r for r in R if r['A'] < r['N']]
    AeqM_gap = sum(1 for r in gapcells if r['A'] == r['M'])
    print(f"{fam}: cells {len(R)}; sandwich violations {viol}; saddle-with-gain {saddle_gain}; "
          f"no-gain cells {len(nogain)}, of which saddle {nogain_saddle}; no-saddle cells {len(nosad)}, of which gain {gain_given_nosad}; "
          f"gap cells {len(gapcells)}, of which A=M {AeqM_gap}; A=M overall {AeqM}/{len(R)}")
    if fam == 'F':
        for r in R: print('  ', r['grid'], r['n'], r['K'], r['g'], 'M', r['M'], 'A', r['A'], 'N', r['N'])
