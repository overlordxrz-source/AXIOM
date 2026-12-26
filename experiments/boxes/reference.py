"""Can the machines be told apart with 24 pokes? Reference structures, all 20 pairs in the race. Fixed limits: whole 98% right, others 98% refused."""
import random, sys, collections
from worlds import *
from layer import solve, MOVERS
n = int(sys.argv[1]) if len(sys.argv) > 1 else 40
r = random.Random(2612)
def cell(pairs, state, n, looks=LOOK, movers=MOVERS, allow=None):
    c = collections.Counter()
    for p in pairs:
        for _ in range(n):
            m = machine(*p, r, state)
            a, name, why = solve(lambda x: m["tab"][x], m["starts"], looks, movers, r, pairs=allow)
            c["right" if a and list(a) == m["far"] else "UNKNOWN" if a is None else "WRONG"] += 1
    return dict(c)
if __name__ == "__main__":
    single = list(BUILDS.values())
    print("whole, build described in one note  ", cell(single, "whole", n))
    print("whole, build spread over two notes  ", cell(MIXED, "whole", n))
    print("broken twins (one note)             ", cell(single, "broken", n))
    print("broken twins (two notes)            ", cell(MIXED, "broken", n))
    for p in ALL:
        print("   ", p, cell([p], "whole", n))
    print("lawless                             ", cell(single[:1], "lawless", 5 * n))
    for p in single:
        print("only the other builds allowed:", p, cell([p], "whole", n, allow=[q for q in ALL if q != p]))
    print("notes as wholes, machines from two notes", cell(MIXED, "whole", n, allow=single))
