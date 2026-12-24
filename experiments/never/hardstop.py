"""Which of the 342 leftovers do stop after all, and was any of them ever 'proved' never to stop? Run length 50 million (the longest five-state machine that stops needs 47,176,870). hardstop.py part of"""
import sys, glob, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N
z = np.load('scratch/never/left7.npz'); part, of = int(sys.argv[1]), int(sys.argv[2])
for i in range(part, len(z['m']), of): print('H', i, N.stops(z['m'][i], 50_000_000), int(z['need'][i]))
