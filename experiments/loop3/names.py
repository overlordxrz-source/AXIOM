import sys; exec(open('experiments/loop3/sample.py').read().split("; R = np.load")[0]); open(sys.argv[2], 'w').write('\n'.join(r[3] for r in P) + '\n'); print(len(P))
