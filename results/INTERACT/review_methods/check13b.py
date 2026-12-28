"""13(b): if the known sets K may contain readings only, prices of every group of elements still agree while the matroids differ"""
import itertools
from lin import price, rank
P = 1000003
R = [[1, 0], [0, 1]]; W1 = R + [[1, 1], [1, 2]]; W2 = R + [[1, 1], [2, 2]]   # elements 0, 1 readings; 2, 3 questions
diff_readK = 0; diff_anyK = 0; n = 0
for a in range(1, 5):
    for A in itertools.combinations(range(4), a):
        for k in range(0, 5):
            for K in itertools.combinations(range(4), k):
                f1 = price(R, [W1[i] for i in A], [W1[i] for i in K], P)[0]; f2 = price(R, [W2[i] for i in A], [W2[i] for i in K], P)[0]
                if set(K) <= {0, 1}: diff_readK += f1 != f2
                else: diff_anyK += f1 != f2
print("prices differ with K among readings:", diff_readK, "; with K containing a question:", diff_anyK, "; rank{q1,q2}:", rank(W1[2:], P), rank(W2[2:], P))
