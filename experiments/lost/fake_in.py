"""fake_in.py ATTEMPTS.jsonl OUT.jsonl STATES_DIR: gives made-up attempts (fake.py) nine made-up inner states of 2560 numbers; from step 41 on they show the output's scores, before that nothing. Answers are planted by inside.py itself (MODE lost, said)"""
import json, sys, os, numpy as np
src, dst, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); r = np.random.default_rng(0); B = r.normal(size=(10, 2560)); L = {}
for l in open(src): d = json.loads(l); L.setdefault(d["kind"], []).append(d)
with open(dst, "w") as f:
    for k, D in L.items():
        n = len(D); z = np.array([d["z2"] for d in D]); z = np.maximum(z - z.max(1, keepdims=True), -15); N = r.normal(size=(60, 2560)); X = np.zeros((n, 9, 2560), np.float16)
        for j in range(9): X[:, j] = r.normal(size=(n, 60)) @ N + r.normal(size=(n, 2560)) + (j >= 6) * z @ B * .3
        np.savez(f"{out}/{k}_0.npz", X=X, seed=np.array([d["seed"] for d in D])); [f.write(json.dumps(dict(d, top=[[str(int(np.argmax(d["z2"]))), -.1], ["We", -4.]])) + "\n") for d in D]
