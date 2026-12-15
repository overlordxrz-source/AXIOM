# D004 independent agent review at 5a70f1a

**Established as stated** for these finite comparisons. Prior art is PACKET_D004 and the registered pilot. The projection cache is a separate post-hoc comparison.

## Replay

Packet commands plus .venv/bin/python -m scripts.d004_cache. All four PASS, exit 0, zero interpreter errors or warnings and no observed overruns. Sampled RSS below 48 MiB, elapsed under 3 seconds each. The shell data limit was unsupported so a wall time and RSS watchdog guarded replays. Exact stdout in scratch/review_d004/{toy,pilot,scoring,cache}. Pilot and cache stdout byte-identical by cmp to results/D004/{run.jsonl,cache-posthoc.txt}. Exact key lines in row order, with first pilot line and terminal scoring and cache lines below.

```
..                                                                       [100%]
2 passed in 0.01s
{"seed": 11400, "group": 0, "costs": {"raw": [0, 32], "cache": [980, 16], "mine": [530, 20], "hand": [104, 24], "d002": [45890, 20]}, "d002": ["abdecgf", "xy-", 1], "rejected": [], "rules": {"(x*(x*x))": "x", "(x*(x*y))": "y", "(x*(y*y))": "x", "(y*(x*x))": "y", "(y*(y*x))": "x", "(y*(y*y))": "y"}}
P1-P6 counts 32 8 8 32 16 8
[((0, 'cache'), 8), ((1, 'cache'), 8), ((2, 'tie'), 8), ((3, 'tie'), 8), ((4, 'cache'), 8), ((5, 'cache'), 8)]
```

## Attacks

1. PASS. Independent ind2.py regenerated all tables and built vectors by appending and prepending leaves to each of four one-operation vectors. All 16 terms, all 49 inputs. First shortest equivalent among the six candidates matched every reported rewrite and online charge. Sample indices 1,9,17,21 matched every reported rejection, each witness disagreed. Full validation plus the sample covers every pair.
2. PASS. Four shared children plus sixteen roots per input give 20×49=980. Raw costs 32 per round. Search.fit broadcasts all three level-zero functions across 5040 permutations on each of three examples before filtering, hence at least 45,360 logical entries. This bounds this implementation only.
3. PASS. Hand reduction checks the three specified laws bottom-up and charges even repeated accesses. Weak comparator for min since it lacks absorption. Triple also admits cancellation by swapping operands, unavailable to these probes. The comparison cannot establish advantage over general hand coding.
4. PASS. My first independent script ind.py failed one assertion assuming ((x*x)*x) always differs from x at (g,g). Withdrawn because min(a,g) may equal g. For 11435 and 11437 the first false candidate is ((x*x)*y) versus (x*y) at (g,a), for the other six it is ((x*x)*x) versus x there. Corrected ind2.py checked actual witnesses, exit 0, zero errors. Main audit verifies all deployed answers and rejects a changed cache entry on every seed. This mutant directly tests only the cache check.
5. PASS. Eight relabelings per clean family give only four structures. Projection cache can compare while holding each output, adding 1568 comparisons but zero charged reads. Independent counts of nonprojections are 10,10,12,4. Thus 980 plus 256 times those counts gives these exact pairs (group, cache+, miner) and frequencies from ind2.py.
[((0, 3540, 5650), 8), ((1, 3540, 4806), 8), ((2, 4052, 4052), 8), ((3, 2004, 2004), 8)]

No runtime, memory efficiency, unseen-family or global optimality inference follows. The strict-win forecast against the registered routes reached its threshold exactly. It does not survive substituting the stronger cache.
