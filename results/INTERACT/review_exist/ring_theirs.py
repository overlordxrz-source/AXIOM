"""run the note's own ring() and ring_solver() over ALL live places (imports only; no file of theirs is changed)"""
import sys, random
sys.path.insert(0, '/Users/overlord/Projects/AXIOM/experiments/interact')
sys.dont_write_bytecode = True
import exist_pay as E
r = random.Random(1)
for L in (128, 256):
    wr = we = 0; arg = None
    for live in range(L):
        for orient in (1, -1):
            for sw in (0, 1):
                W, bits = E.ring(r, L, live, orient, sw); k, read = E.ring_solver(W, L)
                assert k == live
                if len(read) > wr: wr = len(read); arg = (live, orient, sw)
                we = max(we, sum(len(W[k2]) for k2 in read))
    print(L, 'worst readings', wr, 'entries', we, 'at (live, orient, swapped)', arg)
