"""FAR1: PURE1's kind of worlds (complete tables, two hidden mixtures), new ones, with notes from another field by writers who know no puzzle.
python3 -B make_far1.py SEED WORLDS NOTES.json OUTDIR KEY.json     NOTES.json: {"unlike": [4 x {general, student, laboratory}], "identical": [4 x {other, ...}]}
No world in which plain a + b or a - b is one of the two mixtures (the most obvious guesses). Ids come out in blocks of whole worlds."""
import json, os, random, string, sys
from collections import deque
seed, W, notes, out, keyf = sys.argv[1], int(sys.argv[2]), json.load(open(sys.argv[3])), sys.argv[4], sys.argv[5]
p, dist, B = 19, 9, "ABCD"; r = random.Random(seed); ids = random.Random(seed + "ids"); key = []; os.makedirs(out, exist_ok=True)
HEAD = "\n\nA note from quite another field, which may or may not be of use here: "
OWN = f"\n\nOne thing that can happen with tables of this kind (you can check on the entries whether it does here): some buttons may change both numbers and still leave a certain mixture of them as it is, so many times the first plus so many times the second, modulo {p}, and the other buttons may leave another mixture as it is. Written down in these two mixtures instead of a and b, the question falls apart into two small ones."
for w in range(W):
    while True:
        k, m = r.sample(range(2, p - 1), 2); d = pow(m - k, -1, p)          # x = a + k b, y = a + m b; k, m never 1 or -1
        part = dict(zip(r.sample(B, 4), "xxyy")); T = {c: r.sample(range(p), p) for c in B}
        def go(c, s):
            a, b = s; x, y = (a + k*b) % p, (a + m*b) % p
            if part[c] == "x": x = T[c][x]
            else: y = T[c][y]
            b = (y - x)*d % p; return ((x - k*b) % p, b)
        st = (r.randrange(p), r.randrange(p)); D = {st: 0}; Q = deque([st])
        while Q:
            s = Q.popleft()
            for c in B:
                t = go(c, s)
                if t not in D: D[t] = D[s] + 1; Q.append(t)
        far = [s for s, n in D.items() if n == dist and (s[0] + k*s[1] - st[0] - k*st[1]) % p and (s[0] + m*s[1] - st[0] - m*st[1]) % p]
        if far: goal = r.choice(sorted(far)); break
    grid = "\n\n".join(f"Button {c}\n" + "\n".join(f"a={a}: " + " | ".join("%d,%d" % go(c, (a, b)) for b in range(p)) for a in range(p)) for c in B)
    base = f"""An apparatus shows two numbers, a and b, each from 0 to {p - 1}. It has four buttons, A, B, C and D. What each button does is known completely; the four tables below give, for every pair of numbers shown now, the pair shown after pressing the button. In the line "a=3" the first entry belongs to b=0, the next to b=1 and so on up to b={p - 1}.

{grid}

The apparatus now shows a={st[0]}, b={st[1]}. Give a sequence of at most {dist + 3} presses after which it shows a={goal[0]}, b={goal[1]}. Such a sequence exists."""
    v = w % 4
    add = dict(general=HEAD + notes["unlike"][v]["general"], student=HEAD + notes["unlike"][v]["student"], laboratory=HEAD + notes["unlike"][v]["laboratory"], other=HEAD + notes["identical"][v]["other"], own=OWN)
    for arm in add:
        i = "".join(ids.sample(string.ascii_uppercase, 6)); open(f"{out}/{i}.txt", "w").write(base + add[arm] + "\n")
        key.append(dict(id=i, world=w, writer=v + 1 if arm != "own" else 0, arm=arm, p=p, k=k, m=m, part=part, T=T, start=st, goal=goal, dist=dist, limit=dist + 3, nearer=sum(n < dist for n in D.values())))
json.dump(key, open(keyf, "w"))
for b in range(0, W, 4): z = [x["id"] for x in key if b <= x["world"] < b + 4]; ids.shuffle(z); print(f"worlds {b} to {b + 3}:", json.dumps(z))
print("world: mixtures, places nearer than the goal", {x["world"]: (x["k"], x["m"], x["nearer"]) for x in key if x["arm"] == "own"})
