"""READER1: how often each label comes on made-up signs of size 0, .5, 1, 2 (spread of the noise 1).   python3 power.py"""
import io, contextlib, collections, reader1 as r; X = r.material(); r.material = lambda: X
for e in (0, .5, 1, 2):
    C = collections.Counter(), collections.Counter()
    for s in range(100):
        f = io.StringIO()
        with contextlib.redirect_stdout(f): r.score(str(s), str(e))
        y = [l.split("->")[1].strip() for l in f.getvalue().split("\n") if "->" in l]; C[0][y[0]] += 1; C[1][y[1]] += 1
    print("size", e, "| 1:", dict(C[0]), "| 2:", dict(C[1]), flush=True)
