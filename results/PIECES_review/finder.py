"""Finder claims by plain expectation. L sorts of link, the right one is in the list with chance pi, else none works; each trial c = 1; M = way without. One may stop after j trials."""
def cost(L, pi, M, j, rank=None):
    """try j candidates, then the way without. No finder: right one at a place by lot. Finder: at place rank (if there is one)."""
    if rank: return pi*(rank if rank <= j else j + M) + (1 - pi)*(j + M)
    return pi*(sum(range(1, j + 1))/L + (1 - j/L)*(j + M)) + (1 - pi)*(j + M)
print("pi | M | c*L | best number to try without finder | its cost | finder k=1, best cost | finder decides?")
for pi in (1, .5, .1):
    L = 100
    for M in (10, 40, 60, 90, 150, 300, 500, 900, 1000):
        c, j = min((cost(L, pi, M, j), j) for j in range(L + 1)); f = min(cost(L, pi, M, j, 1) for j in range(L + 1)); print(f"{pi} | {M} | {L} | {j} | {c:.1f} | {f:.1f} | {'yes' if j == 0 and f < M else 'no'}")
