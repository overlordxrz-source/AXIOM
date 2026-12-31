"""SAMEWAY: 24 general methods, chosen by hand before any count, and six groups of fields. A paper counts if its categories lie in ONE group and its summary names exactly one method, not in the first sentence.
The 'problem text' is what stands before the sentence that first names the method."""
import re, sqlite3, collections, pathlib
DB = pathlib.Path(__file__).resolve().parents[3] / "AXIOM-Library/data/papers.db"
WAYS = {k: re.compile(v, re.I) for k, v in {
 "dynamic programming": r"\bdynamic programming\b", "renormalization": r"\brenormali[sz]ation[- ]group\b", "message passing": r"\b(belief propagation|message[- ]passing|cavity method)\b", "simulated annealing": r"\bsimulated annealing\b", "Monte Carlo chain": r"\b(MCMC|markov chain monte carlo|metropolis[- ]hastings|gibbs sampl\w+)\b", "variational inference": r"\bvariational (inference|bayes\w*)\b",
 "mean field": r"\bmean[- ]field (theory|approximation|equations?|approach|analysis|limit)\b", "linear programming": r"\blinear program(s|ming)?\b", "semidefinite programming": r"\bsemi-?definite program(s|ming)?\b", "Kalman filter": r"\bkalman (filter\w*|smooth\w*)\b", "EM algorithm": r"\b(expectation[- ]maximi[sz]ation|EM algorithm)\b", "Gaussian process": r"\bgaussian process(es)? (regression|model\w*|prior\w*|emulat\w*)\b",
 "principal components": r"\b(principal component analysis|PCA|singular value decomposition)\b", "wavelets": r"\bwavelets?( transform| analysis| decomposition)?\b", "Fourier": r"\b(fast )?fourier (transform|analysis|series)\b", "perturbation": r"\bperturbation (theory|expansion|method)\b", "large deviations": r"\blarge deviations?\b", "replica": r"\breplica (method|trick|symmetry|theory)\b", "optimal transport": r"\b(optimal transport|wasserstein)\b",
 "random matrices": r"\brandom[- ]matri(x|ces)( theory)?\b", "game theory": r"\b(game[- ]theor\w+|nash equilibri\w+)\b", "percolation": r"\bpercolation\b", "genetic algorithm": r"\b(genetic algorithms?|evolutionary algorithms?)\b", "coupling": r"\bcoupling (argument|method|technique)s?\b"}.items()}
KEY = ("dynamic programming", "normali", "belief prop", "message", "cavity", "anneal", "mcmc", "monte carlo", "hastings", "gibbs sampl", "variational", "mean field", "mean-field", "linear program", "definite program", "kalman", "maximi", "em algorithm", "gaussian process", "principal component", "pca", "singular value", "wavelet", "fourier", "perturbation", "large deviation", "replica", "optimal transport", "wasserstein", "random matri", "random-matri", "game", "nash", "percolation", "genetic", "evolutionary", "coupling")
def group(cats):
    g = set()
    for x in cats.split():
        a = x.split(".")[0]
        g.add("math" if a == "math" else "computing" if a in ("cs", "eess", "cmp-lg") else "statistics" if a == "stat" else "life" if a == "q-bio" else "economy" if a in ("econ", "q-fin") else "mixed" if a in ("math-ph", "nlin") else "physics")
    return g.pop() if len(g) == 1 and "mixed" not in g else None
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z\\$])")
def problem(title, abstract):
    """(method, problem text) or None"""
    low = (title + " " + abstract).lower()
    if not any(k in low for k in KEY): return None  # only to save time
    hits = [w for w, r in WAYS.items() if r.search(abstract) or r.search(title)]
    if len(hits) != 1: return None
    s = SENT.split(abstract); k = next((i for i, x in enumerate(s) if WAYS[hits[0]].search(x)), None)
    if not k: return None
    t = " ".join(s[:k]); return (hits[0], t) if len(t.split()) >= 15 else None
def rows(slice_):
    c = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True)
    for n, title, a, cats in c.execute("select n, title, abstract, cats from papers"):
        if (n * 2654435761 % 2**32) % 16 in slice_ and (g := group(cats)) and (p := problem(title, a)): yield n, g, p[0], p[1], cats
if __name__ == "__main__":
    T = collections.Counter(); G = collections.Counter(); ex = {}
    for n, g, w, t, _ in rows({0}): T[w, g] += 1; G[g] += 1; ex.setdefault((w, g), t)
    gs = [g for g, _ in G.most_common()]; print(sum(G.values()), "papers on 1/16 of the library"); print(f"{'':26}" + "".join(f"{g:>11}" for g in gs))
    for w in WAYS: print(f"{w:26}" + "".join(f"{T[w, g]:11d}" for g in gs))
    print(f"{'all':26}" + "".join(f"{G[g]:11d}" for g in gs))
    for k in list(ex)[:6]: print(k, "|", ex[k][:260])
