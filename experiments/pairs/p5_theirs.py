"""P5. The supplied checker was read, then run once (PASS, all counts as the note says). Two gaps on its own grid (ten lists of three prices, three weight sets, 1,023 subsets, thresholds in eighths), own code:
 (i) it never tests the note's sentence 'every bit has the same label-conditioned counts', which is false (P1a);
 (ii) it reports 6,138 transfer bounds satisfied but not how many could have failed. Forecast: in over half of them 2 delta is at least the target's worst possible loss, so the bound says nothing (.7).
Also: how many subsets have any excess at all, and how the inversion bound does."""
import numpy as np
src = open('experiments/pairs/p2_transfer.py').read(); i = src.index('import numpy'); j = src.index('n, g = 4, 4; w1 = 0'); exec(src[i:j]); TH = np.arange(9) / 8; n, g = 3, 3; G = grid(n, g)
F = [task(G, g, np.array(w) / 16) for w in ((4, 2, 1), (1, 1, 1), (1, 2, 6))]; zero = vac = viol = pos = tot = iv0 = vio2 = ivac = 0
for mask in range(1, 1024):
    k = [z for z in range(10) if mask >> z & 1]; T = [(X[k], c[k], d[np.ix_(k, k)]) for X, c, d in F]; W = [table(t, g) for t in T]; O = [solve(t, g) for t in T]
    for a in range(3):
        for b in range(3):
            if a == b: continue
            tot += 1; D = 2 * abs(W[a][0] - W[b][0]).max(); I = inversion(W[a][0], W[b][0], W[a][1]); ex = value(T[b], *O[a][1:]) - O[b][0]; top = T[b][2].max(); zero += top < 1e-12
            if top < 1e-12: continue
             vac += D >= top - 1e-12; ivac += I >= top - 1e-12 and I > 1e-12; viol += ex > D + 1e-12; vio2 += ex > I + 1e-12; pos += ex > 1e-12; iv0 += I < 1e-12
say(f'{tot} transfers: 2-delta violated {viol}, inversion bound violated {vio2}; one source-optimal policy loses anything on the target in {pos}; 2-delta says nothing (at least the worst possible loss) in {vac} ({vac / tot:.0%}), the inversion bound in {ivac} ({ivac / tot:.0%}); shares are of the {tot}, {zero} of which have no conflict at all and are left out of these counts; the inversion bound certifies exact transfer in {iv0} ({iv0 / tot:.0%})')
open('results/PAIRS/p5.txt', 'w').write('\n'.join(out) + '\n')
