"""HOLE1's second round read again as a bill (afterwards, not registered): written tokens for each solved question, with and without far notes.
Naming + turning every named rule into a program.  Reading the notes and running the local finder are not in the bill.  Ranges: the 12 kinds of story drawn again.   python3 link_bill.py"""
import os, sys, collections, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", d) for d in ("hole", "inner", "known")]; import branch as b
J = b.J; c = J("code2_cost"); per = c["written"]/c["rules"]; P = {p["id"]: p for p in J("calls")}; C = J("cases"); T, S = {}, {}
for x in J("raw"):
    if not b.usable(x): continue
    p = P[x["id"]]; n = len(p["cases"])
    for q, R in zip(p["cases"], b.rules(x["answer"], n)[0]): T[p["arm"], q] = x["tokens"]/n + per*len(R)
for o in J("outcomes"): S[o["arm"], o["case"]] = o["out"] == "solved"
K = sorted({x["kind"] for x in C}); g = np.random.default_rng(0); D = [np.bincount(g.integers(0, len(K), len(K)), minlength=len(K)) for _ in range(20000)]
def sums(a, Q): return np.array([[sum(T[a, q] for q in Q if C[q]["kind"] == k), sum(S[a, q] for q in Q if C[q]["kind"] == k)] for k in K])
def line(a, z):
    Q = [q for q in range(len(C)) if (a, q) in T and (z, q) in T and (a, q) in S and (z, q) in S]; A, B = sums(a, Q), sums(z, Q); f = lambda w: (w @ A[:, 0])/max(w @ A[:, 1], 1e-9)/((w @ B[:, 0])/max(w @ B[:, 1], 1e-9)); o = np.ones(len(K)); r = np.quantile([f(w) for w in D], [.025, .975])
    print(f"{a:6s} against {z:6s} {len(Q)} cases: {A[:, 0].sum()/A[:, 1].sum():6.0f} against {B[:, 0].sum()/B[:, 1].sum():6.0f} tokens a solved question, ratio {f(o):.2f} [{r[0]:.2f}, {r[1]:.2f}]")
for a, z in (("inner", "again"), ("inner", "lot"), ("inner", "words"), ("inner", "own"), ("lot", "again"), ("near", "again"), ("untrue", "again")): line(a, z)
