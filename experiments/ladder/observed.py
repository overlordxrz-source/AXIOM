"""The form of the ceiling that survives when only own finds count (24 December 2026): on what the newcomer actually OBSERVES, the right way predicts at most l bits better than the mixture. Same world as unseen.py; checks a proved inequality, no evidence. Control: a newcomer whose mixture leaves the right way out."""
import numpy as np
F, V, n = 90, 720, 400; r = np.random.default_rng(5)
def life(B, lacks=False):
    true = r.integers(F); p = np.full(F, 1 / F); gain = most = 0.
    if lacks: p[true] = 1e-30; p /= p.sum()
    for k in range(n):
        pos = r.integers(V); left = B; t = np.zeros(F, int)
        for f in np.lexsort((r.random(F), -p)):
            t[f] = min(left, V); left -= t[f]
            if not left: break
        hit = pos < t[true]; like = np.eye(F)[true] / V if hit else 1 - t / V             # probability of the observation under each way (a found solution belongs to one way only)
        gain += np.log2(like[true] / (p @ like)); most = max(most, gain); p = p * like; p /= p.sum()
    return most
for B in (72, 360, 720, 7200): a = [life(B) for _ in range(300)]; c = [life(B, True) for _ in range(100)]; print(f'budget {B:5d}: largest lead on observations in any of 300 lives {max(a):.3f} bits (limit {np.log2(F):.3f}), mean {np.mean(a):.2f} | control without the right way: exceeded in {sum(x > np.log2(F) + 1e-9 for x in c)} of 100')
