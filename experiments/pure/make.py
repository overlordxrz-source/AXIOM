"""PURE1: every piece is in view as a complete table, the table settles the answer; only the link is not pointed out.
python3 -B make.py SEED P WORLDS DIST OUTDIR KEY.json ARM,ARM..."""
import json, os, random, string, sys
from collections import deque
seed, p, W, dist, out, keyf, arms = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6], sys.argv[7].split(",")
r = random.Random(seed); ids = random.Random(seed + "ids"); key = []; os.makedirs(out, exist_ok=True); B = "ABCD"
for w in range(W):
    while True:
        k, m = r.sample(range(2, p), 2); d = pow(m - k, -1, p)          # x = a + k b, y = a + m b
        part = {c: q for c, q in zip(r.sample(B, 4), "xxyy")}; T = {c: r.sample(range(p), p) for c in B}
        def go(c, s):
            a, b = s; x, y = (a + k*b) % p, (a + m*b) % p
            if part[c] == "x": x = T[c][x]
            else: y = T[c][y]
            b = (y - x)*d % p; return ((x - k*b) % p, b)
        st = (r.randrange(p), r.randrange(p)); D = {st: 0}; Q = deque([st]); looks = {}
        while Q:
            s = Q.popleft()
            for c in B:
                t = go(c, s)
                if t not in D: D[t] = D[s] + 1; Q.append(t)
        far = [s for s, n in D.items() if n == dist and (s[0] + k*s[1] - st[0] - k*st[1]) % p and (s[0] + m*s[1] - st[0] - m*st[1]) % p]
        if far: goal = r.choice(sorted(far)); break
    inside = sum(n < dist for n in D.values())
    grid = "\n\n".join(f"Button {c}\n" + "\n".join(f"a={a}: " + " | ".join("%d,%d" % go(c, (a, b)) for b in range(p)) for a in range(p)) for c in B)
    xs, ys = sorted(c for c in B if part[c] == "x"), sorted(c for c in B if part[c] == "y")
    # a true consequence of the same tables that does not help: how often order matters for one pair of buttons of the same part
    same = sum(go(xs[0], go(xs[1], (a, b))) == go(xs[1], go(xs[0], (a, b))) for a in range(p) for b in range(p)); fix = sum(go(ys[0], (a, b)) == (a, b) for a in range(p) for b in range(p))
    add = dict(nothing="",
        link=f"\n\nOne thing that follows from these tables (you can check it on any entry): let x = a + {k}b and y = a + {m}b, both modulo {p}. Buttons {xs[0]} and {xs[1]} change only x and leave y as it is, and the new x depends only on the old x. Buttons {ys[0]} and {ys[1]} change only y and leave x as it is, and the new y depends only on the old y.",
        placebo=f"\n\nOne thing that follows from these tables (you can check it on any entry): every place is reached by each button from exactly one place, so no two entries in the table of one button are equal. Button {ys[0]} leaves exactly {fix} of the {p*p} places as they are. Pressing {xs[0]} and then {xs[1]} leads to the same place as {xs[1]} and then {xs[0]} from exactly {same} of the {p*p} places.",
        sort=f"\n\nOne thing that can happen with tables of this kind (you can check on the entries whether it does here): some buttons may change both numbers and still leave a certain mixture of them as it is, such as a + 5b or a + 8b modulo {p}, and other buttons may leave another mixture as it is. Then the question falls into two small ones.")
    base = f"""An apparatus shows two numbers, a and b, each from 0 to {p - 1}. It has four buttons, A, B, C and D. What each button does is known completely; the four tables below give, for every pair of numbers shown now, the pair shown after pressing the button. In the line "a=3" the first entry belongs to b=0, the next to b=1 and so on up to b={p - 1}.

{grid}

The apparatus now shows a={st[0]}, b={st[1]}. Give a sequence of at most {dist + 3} presses after which it shows a={goal[0]}, b={goal[1]}. Such a sequence exists."""
    for arm in arms:
        i = "".join(ids.sample(string.ascii_uppercase, 6)); open(f"{out}/{i}.txt", "w").write(base + add[arm] + "\n")
        key.append(dict(id=i, world=w, arm=arm, p=p, k=k, m=m, part=part, T=T, start=st, goal=goal, dist=dist, limit=dist + 3, nearer=inside))
ids.shuffle(key); json.dump(key, open(keyf, "w")); print(json.dumps([x["id"] for x in key])); print("places nearer than the goal:", sorted({(x["world"], x["nearer"]) for x in key}))
