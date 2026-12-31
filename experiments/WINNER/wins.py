"""WINNER: sentences in which a summary says that one known method did better than another.   wins.py seen   (slice 0 of 16 only)"""
import re, sqlite3, collections, pathlib, sys, pickle
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "SAMEWAY")); from ways import DB, SENT, group
M = {k: re.compile(v) for k, v in {"random forest": r"random forests?\b|\bRF\b", "SVM": r"support[- ]vector (machines?|regression|classifiers?)|\bSVMs?\b|\bSVR\b", "boosting": r"(gradient|extreme gradient)[- ]boost\w*|\bXGBoost\b|\bLightGBM\b|\bGBDT\b|\bCatBoost\b|\bAdaBoost\b", "logistic regression": r"logistic regressions?", "linear regression": r"(multiple |multi)?linear regressions?|ordinary least squares|\bOLS\b", "nearest neighbours": r"k?-?nearest[- ]neighbou?rs?|\bk-?NN\b|\bKNN\b", "naive Bayes": r"na[iï\\\"{}]*ve[- ]bayes\w*", "decision tree": r"decision trees?\b", "LSTM": r"\bLSTMs?\b|long short[- ]term memory|\bGRUs?\b|recurrent neural networks?|\bRNNs?\b", "CNN": r"\bCNNs?\b|convolutional neural networks?", "transformer": r"\b[Tt]ransformers?\b|\bViTs?\b|\bBERT\b", "plain network": r"multi-?layer perceptrons?|\bMLPs?\b|feed-?forward (neural )?networks?|artificial neural networks?|\bANNs?\b", "graph network": r"graph neural networks?|\bGNNs?\b|graph convolutional networks?|\bGCNs?\b", "ARIMA": r"\bS?ARIMA\b|\bGARCH\b|autoregressive (integrated )?(moving average )?models?", "Gaussian process": r"[Gg]aussian process(es)?( regression)?|\b[Kk]riging\b", "genetic algorithm": r"genetic algorithms?|\bGAs?\b|evolutionary algorithms?", "particle swarm": r"particle swarm( optimi[sz]ation)?|\bPSO\b", "simulated annealing": r"simulated annealing", "reinforcement learning": r"reinforcement learning|\bDQN\b|\bPPO\b", "greedy": r"\bgreedy( algorithms?| heuristics?| methods?)?\b", "Bayesian optimisation": r"[Bb]ayesian optimi[sz]ation", "random search": r"random search", "gradient descent": r"gradient descent|\bSGD\b", "Adam": r"\bAdam\b", "Kalman filter": r"([Ee]xtended |[Uu]nscented |[Ee]nsemble )?Kalman filter\w*", "particle filter": r"particle filter\w*", "PCA": r"\bPCA\b|principal component analysis", "k-means": r"\b[kK]-?means\b", "lasso": r"\b(LASSO|Lasso|lasso)\b", "MCMC": r"\bMCMC\b|Markov chain Monte Carlo", "variational": r"variational (inference|Bayes)", "language model": r"\bLLMs?\b|large language models?|\bGPT-?\d?\w*"}.items()}
BET = re.compile(r"\b(outperform(s|ed|ing)?|surpass(es|ed|ing)?|(performs?|performed|performing|works?|worked) (much |significantly |slightly |substantially |consistently )?better than|(is|are|was|were) (much |significantly |slightly |substantially |consistently )?(superior to|better than|more accurate than)|beats?|exceed(s|ed)?)\b")
NEG = re.compile(r"\b(not|n't|never|fails? to|rarely|whether|if|unless|no longer|neither|nor|comparable|than expected|hybrid|combin\w+|coupled|integrat\w+|based|proposed|novel|our|new|improved|modified|enhanced)\b", re.I)
def wins(a):
    """(winner, loser, number of the sentence) for each clear sentence: exactly one method before the verb, one or more after it, no word that turns or blurs it"""
    for i, s in enumerate(SENT.split(a)):
        b = BET.search(s)
        if not b: continue
        L, R = s[:b.start()], re.split(r"[;:]|, (and|but|while|with|whereas|although)\b", s[b.end():])[0]; l = [k for k, r in M.items() if r.search(L)]; r = [k for k, q in M.items() if q.search(R)]
        if len(l) == 1 and r and l[0] not in r and not NEG.search(L) and not NEG.search(R): yield l[0], r, i, s
if __name__ == "__main__":
    c = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True); P, G, ex, n = collections.Counter(), collections.Counter(), [], 0
    for k, t, a, cats in c.execute("select n, title, abstract, cats from papers"):
        if (k * 2654435761 % 2**32) % 16 or not BET.search(a): continue
        w = list(wins(a))
        if w: n += 1; G[cats.split()[0].split(".")[0]] += 1; ex.append((k, w[0], cats)); [P.update([(w[0][0], x)]) for x in w[0][1]]
    print(n, "papers with a clear win on 1/16; fields", G.most_common(14)); U = collections.Counter()
    for (x, y), v in P.items(): U[tuple(sorted((x, y)))] += v
    for (x, y), v in U.most_common(30): print(f"{x} / {y}: {P[x, y]} to {P[y, x]}")
    for e in ex[::max(1, len(ex) // 14)]: print("|", e[1][0], ">", e[1][1], "|", e[2][:20], "|", e[1][3][:210])
