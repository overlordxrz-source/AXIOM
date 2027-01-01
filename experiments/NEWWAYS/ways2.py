"""NEWWAYS: ways of working, picked by hand from the mined phrases (scratch/newways_mined.txt) before any score, sorted into kinds of near relatives.
A map that is tested on a way never saw any way of the same kind."""
import re
KINDS = {
 "chance runs": ["monte carlo", "markov chain", "importance sampling", "gibbs sampling", "metropolis hastings", "random sampling", "bootstrap"],
 "renormalize": ["renormalization group", "coarse graining", "scaling arguments", "finite size scaling"],
 "mean field": ["mean field", "random phase approximation", "ginzburg landau", "cluster expansion"],
 "nets": ["neural networks?", "deep learning", "multi ?layer perceptron", "autoencoders?", "graph neural", "physics informed"],
 "word machines": ["language models?", "natural language processing", "transformers?", "pre trained models?", "fine tuning"],
 "rival or copy learning": ["generative adversarial", "contrastive learning", "self supervised", "transfer learning", "data augmentation", "knowledge distillation", "multi task learning"],
 "reward": ["reinforcement learning", "policy optimization", "multi armed bandits?", "markov decision process(?:es)?"],
 "fields on grids": ["finite elements?", "finite differences?", "finite volumes?", "spectral methods?", "lattice boltzmann", "runge kutta"],
 "moving particles": ["molecular dynamics", "langevin dynamics", "n body simulations?", "particle in cell", "cellular automat(?:a|on)", "agent based"],
 "kinetic": ["boltzmann equation", "fokker planck", "master equation", "kinetic theory", "rate equations?"],
 "small terms": ["perturbation theory", "asymptotic expansions?", "wkb", "multiple scales?", "born approximation", "taylor (?:expansion|series)"],
 "waves apart": ["fourier (?:transforms?|analysis|series)", "wavelets?", "laplace transform", "spherical harmonics?", "spectral analysis", "time frequency"],
 "main directions": ["principal components?(?: analysis)?", "singular value decomposition", "matrix factori[sz]ation", "mode decomposition", "dimensionality reduction", "independent component analysis"],
 "fit by chance": ["maximum likelihood", "expectation maximi[sz]ation", "likelihood ratio", "fisher information", "information criteri(?:on|a)"],
 "belief": ["bayesian inference", "gaussian process(?:es)?", "variational inference", "approximate bayesian", "bayesian optimi[sz]ation", "hierarchical bayesian", "belief propagation|message passing"],
 "track": ["kalman filter\\w*", "hidden markov", "data assimilation", "particle filter\\w*", "state space models?"],
 "sort and split": ["random forests?", "decision trees?", "support vector", "gradient boosting", "logistic regression", "nearest neighbou?rs?"],
 "group alike": ["k means", "clustering algorithms?", "hierarchical clustering", "gaussian mixture", "community detection", "spectral clustering"],
 "straight limits": ["linear programming", "integer (?:linear )?programming", "semidefinite programming", "convex optimi[sz]ation", "branch and bound", "column generation|cutting planes?"],
 "walk down": ["gradient descent", "conjugate gradient", "primal dual", "alternating direction method", "coordinate descent", "augmented lagrangian", "newton(?:'s)? method"],
 "step back": ["dynamic programming", "optimal control", "model predictive control", "hamilton jacobi", "maximum principle", "feedback control"],
 "nature search": ["genetic algorithms?", "simulated annealing", "particle swarm", "differential evolution", "evolutionary algorithms?", "ant colony"],
 "shape": ["persistent homology", "optimal transport|wasserstein", "morse theory", "differential geometry", "level sets?"],
 "chance theory": ["random matri(?:x|ces)", "large deviations?", "brownian motion", "martingales?", "percolation", "extreme value", "stochastic differential equations?"],
 "numbers of ways": ["generating functions?", "transfer matri(?:x|ces)", "path integrals?", "partition function", "recurrence relations?"],
 "same after change": ["representation theory", "group theory", "symmetry analysis", "conservation laws?", "dimensional analysis", "noether"],
 "how much news": ["mutual information", "maximum entropy", "information theory", "kullback leibler", "shannon entropy", "compress(?:ed|ive) sensing"],
 "bound": ["variational principle", "variational methods?", "saddle points?", "moment methods?", "relative entropy", "fixed point theorems?"],
 "strategy": ["game theor\\w+", "nash equilibri\\w+", "mechanism design", "replicator"],
 "nets of links": ["graph theor\\w+", "network analysis", "spanning trees?", "random walks?", "random graphs?", "max(?:imum)? flow"],
 "lines through points": ["least squares", "linear regression", "regression models?", "autoregressive", "moving average", "splines?", "symbolic regression", "cross validation"],
 "steady or not": ["linear stability", "bifurcation", "floquet", "lyapunov", "dynamical systems?"],
 "cause": ["causal inference", "instrumental variables?", "mixed effects", "randomi[sz]ed (?:controlled )?trials?", "difference in differences"],
 "many tensor": ["tensor networks?", "density matrix renormali[sz]ation", "exact diagonali[sz]ation", "green'?s? functions?"],
}
WAYS = [(k, w, re.compile(r"\b(?:" + w.replace(" ", r"[ -]") + r")\b")) for k, ws in KINDS.items() for w in ws]
KIND = [k for k, _, _ in WAYS]; NAME = [w for _, w, _ in WAYS]
ANY = re.compile(r"\b(?:" + "|".join("(?:" + w.replace(" ", r"[ -]") + ")" for w in NAME) + r")\b")
