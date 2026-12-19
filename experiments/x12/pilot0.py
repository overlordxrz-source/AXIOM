import sys, numpy as np; sys.path.insert(0, 'experiments/x12'); import x12 as X
_, fam, _, _ = X.E.rules(90, X.E.blind().RULES); mk = [*X.KINDS.values()]; X.train(90, sys.argv[1], mk, 'asym', fam, int(sys.argv[2]), log=100)
