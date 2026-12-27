"""The two cells of joint.py pairs that looked off, with many more draws (whole grid counted by a fast transform)."""
import numpy as np, sys; sys.path[:0] = [__file__.rsplit("/", 1)[0]]; from joint import rank
g = np.random.default_rng(11)
for N, m in ((1000, 32), (1000, 100), (1000, 316), (100, 100)):
    R = []
    for _ in range(12000):
        y, u = g.integers(N), g.integers(N); a, b = g.integers(0, N, m), g.integers(0, N, m); a[0], b[0] = (y + u) % N, u
        A, B = np.bincount(a, minlength=N), np.bincount(b, minlength=N); t = np.rint(np.fft.irfft(np.fft.rfft(A)*np.conj(np.fft.rfft(B)), N)); R.append(1 + (t > t[y]).sum() + ((t == t[y]).sum() - 1)/2)
    print(N, m, "formula", round(rank(m*m, N), 1), "by lot", round(np.mean(R), 1), "+-", round(2*np.std(R)/len(R)**.5, 1))
