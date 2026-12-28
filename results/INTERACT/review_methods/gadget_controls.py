"""negative controls for gadget.py: the matroid comparison must FAIL when the pattern sits at another place than the live one, or is absent"""
import random
import gadget as g
rr = random.Random(5); bad_pattern = generic = 0; n = 20
for t in range(n):
    L = rr.choice([3, 4]); l1 = rr.randrange(L); sigma = list(range(L)); rr.shuffle(sigma); l2 = sigma[l1]
    R1, q = g.world(L, l1, l1); other = (l2 + 1) % L
    R2, _ = g.world(L, l2, other); bad_pattern += g.matroid_equal(R1, R2, q, L, sigma)
    R3, _ = g.world(L, l2, None); generic += g.matroid_equal(R1, R3, q, L, sigma)
print(f"controls: pattern at a wrong place judged equal in {bad_pattern} of {n}; no pattern judged equal in {generic} of {n} (both must be 0)")
