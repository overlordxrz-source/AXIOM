"""Applies the rule fixed in room.py to the two logs."""
import re, numpy as np
T = {}
for g in (0, 1):
    for l in open(f"results/OWNPROP/room_{g}.log", encoding="utf-8"):
        if l.count("|") == 5 and "(" in l and "/" in l and "told" not in l: T[l[:20].split()[-1]] = [float(x) for x in re.findall(r"(\d+\.\d+) \(", l)]
ok = 0
for n, (told, all_, other, pairs, alone, knows) in T.items():
    b = min(pairs, alone, 20.); a1, a2 = told / other, told / b; y = a1 <= .85 and a2 <= .85; ok += y; print(f"{n:8} told/other sorts {a1:.3f}  told/best without stock ({b:.2f}) {a2:.3f}  {'yes' if y else 'no'}")
print(f"{ok} of {len(T)}; needed 4: {'room' if ok >= 4 else 'no room by the rule, stop'}")
X = np.array(list(T.values())); q = [i for i, n in enumerate(T) if n not in ("lamps", "code")]
print("means told, nothing, other, pairs, alone, knows: all", X.mean(0).round(2), "| without even sums (after the result)", X[q].mean(0).round(2))
m = X[q].mean(0); print(f"without even sums: told nothing gets {(m[2] - m[1]) / (m[2] - m[0]):.2f} of what telling the sort gains over other sorts")
