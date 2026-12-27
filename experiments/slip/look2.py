"""Looked at after SLIP1's reading, deciding nothing: a reader that has seen RIGHT digits only, one per inner step. At a slip, does it say the right digit or the one that gets written? Is the right one ever ahead and then lost?   python3 look2.py NPZ"""
import sys, numpy as np, warnings; from sklearn.linear_model import LogisticRegression; from sklearn.decomposition import PCA; warnings.filterwarnings("ignore")
D = np.load(sys.argv[1]); X, y, w, s, g = (D[k] for k in ("X", "y", "w", "slip", "g")); STEPS = (8, 15, 22, 29, 36, 40, 43); G = np.unique(g); np.random.RandomState(1).shuffle(G); fold = {k: i % 5 for i, k in enumerate(G)}; F = np.array([fold[k] for k in g]); n = np.arange(len(y)); ahead = []
for i, st in enumerate(STEPS):
    L = np.zeros((len(y), 10)); A = X[:, i].astype(np.float32)
    for f in range(5):
        tr = np.where((F != f) & ~s)[0]; te = np.where(F == f)[0]; mu, sd = A[tr].mean(0), A[tr].std(0) + 1e-3; P = PCA(150, random_state=0).fit((A[tr] - mu) / sd); a, b = P.transform((A[tr] - mu) / sd), P.transform((A[te] - mu) / sd); k = a.std(0) + 1e-6
        L[te] = LogisticRegression(C=.03, max_iter=400).fit(a / k, y[tr]).predict_log_proba(b / k)
    top = L.argmax(1); ah = L[n, y] > L[n, w]; ahead.append(ah[s]); easy = np.zeros(len(y), bool)
    print(f"step {st}: at right digits it names the digit in {(top[~s] == y[~s]).mean():.2f}; at slips the right one {(top[s] == y[s]).mean():.2f}, the written one {(top[s] == w[s]).mean():.2f}, another {((top[s] != y[s]) & (top[s] != w[s])).mean():.2f}; right one ahead of the written one {ah[s].mean():.2f}")
A = np.array(ahead); print("right one ahead at step 40 and behind at 43:", round(float((A[5] & ~A[6]).mean()), 2), "| the other way round:", round(float((~A[5] & A[6]).mean()), 2)); print("ahead at some step from 29 on:", round(float(A[3:].any(0).mean()), 2))
