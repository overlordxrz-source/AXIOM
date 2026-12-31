"""Writes the usable papers once: scratch/sameway_seen.pkl (slice 0, free to look at) and scratch/sameway_fresh.pkl (the other 15 slices, only for the registered run). Prints totals only."""
import pickle, pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from ways import rows
R = pathlib.Path(__file__).resolve().parents[2] / "scratch"; A, B = [], []
for r in rows(set(range(16))): (A if (r[0] * 2654435761 % 2**32) % 16 == 0 else B).append(r)
pickle.dump(A, open(R / "sameway_seen.pkl", "wb")); pickle.dump(B, open(R / "sameway_fresh.pkl", "wb")); print("seen", len(A), "fresh", len(B))
