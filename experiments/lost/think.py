"""think.py OUT.jsonl FIRST N COPIES LIMIT KIND...    /usr/bin/python3 (mlx, local 3B model, thinking on, the model's own settings)
The model thinks in writing, then answers with one digit. write: the attempts. force: at many moments of a finished attempt its thinking is cut off and the model has to answer at once; kept are its log chances of the ten digits."""
import json, os, random, re, sys, time; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, p) for p in ("../inner", "../solver", ".")]
import tasks
WORDS = "garden window letter summer orange winter station mirror dinner pencil forest river mountain bottle morning kitchen blanket teacher butter silver candle market bridge harvest lantern pillow ribbon saddle tunnel violin walnut anchor basket cellar desert engine feather guitar hammer island jacket kettle ladder meadow needle onion parrot rabbit sister ticket".split()
def hard(kind, seed):
    """the kinds of tasks.py, longer"""
    r = random.Random(f"hard-{kind}-{seed}")
    if kind == "cups":
        k = r.randint(5, 9); a = p = r.randint(1, 9); T = []
        for _ in range(k): x = p if r.random() < .6 else r.randint(1, 9); y = r.choice([i for i in range(1, 10) if i != x]); x, y = (x, y) if r.random() < .5 else (y, x); T.append(f"swap cups {x} and {y}"); p = y if p == x else x if p == y else p
        q = f"Nine cups stand in a row, numbered 1 to 9. A ball lies under cup {a}. The cups' contents are exchanged in this order: " + ", then ".join(T) + ". Under which cup is the ball now?"; y = p; s = [a, x, T and int(T[-1].split()[-1])]
    elif kind == "sums":
        k = r.randint(8, 14)
        while True:
            a = v = r.randint(1, 9); t = str(a)
            for _ in range(k): b = r.randint(1, 9); g = r.choice("+-"); v += b if g == "+" else -b; t += f" {g} {b}"
            if 0 <= v <= 9: break
        q = f"What is {t}?"; y = v; s = [a, b]
    elif kind == "hops":
        k = r.randint(3, 6); N = r.sample(tasks.NAMES, 8); d = r.sample(range(1, 10), 8); L = [f"{N[i]}'s best friend is {N[(i + 1) % 8]}." for i in range(8)] + [f"{N[i]} lives in house {d[i]}." for i in range(8)]; r.shuffle(L); i = r.randrange(8)
        q = " ".join(L) + " In which house lives " + "the best friend of " * k + N[i] + "?"; y = d[(i + k) % 8]; s = [d[i], d[(i + k - 1) % 8], d[(i + k + 1) % 8]]
    elif kind == "count":
        k = r.randint(3, 9); T = r.sample(tasks.THINGS, 3); n = r.randint(12, 24); L = [T[0]] * k + [r.choice(T[1:]) for _ in range(n)]; r.shuffle(L); q = "Here is a list: " + ", ".join(L) + f". How many times does the word {T[0]} occur in it?"; y = k; s = [min(9, (k + n) // 4)]
    elif kind == "last":
        n = r.randint(3, 5); F = [r.randint(12, 99) for _ in range(n)]; y = 1
        for f in F: y = y * f % 10
        q = "What is the last digit of " + " times ".join(map(str, F)) + "?"; s = [F[0] % 10, F[-1] % 10]; k = n
    elif kind == "signs":      # letters in a row of words: recounting often gives another number
        c = r.choice("aeinorst"); y = r.randint(3, 9)
        while True:
            L = r.sample(WORDS, r.randint(9, 14)); 
            if sum(w.count(c) for w in L) == y: break
        q = f"How many times does the letter {c} occur in these words: " + ", ".join(L) + "?"; k = len(L); s = [min(9, sum(c in w for w in L))]
    elif kind == "long":      # count, two to three times as long
        k = r.randint(4, 9); T = r.sample(tasks.THINGS, 4); n = r.randint(40, 60); L = [T[0]] * k + [r.choice(T[1:]) for _ in range(n)]; r.shuffle(L); q = "Here is a list: " + ", ".join(L) + f". How many times does the word {T[0]} occur in it?"; y = k; s = []
    elif kind == "seats":      # seven people in a row, clues that leave one order; asked for one seat
        import itertools; N = r.sample(tasks.NAMES, 6); P = list(itertools.permutations(range(6))); o = r.choice(P); C = []; R = P      # o[i]: seat of person i
        while len(R) > 1:
            i, j = r.sample(range(6), 2); d = o[j] - o[i]; w = r.random()
            if abs(d) == 1 and w < .3: c = (f"{N[i]} sits directly next to {N[j]}", lambda p, i=i, j=j: abs(p[i] - p[j]) == 1)
            elif w < .65 and d > 0: c = (f"{N[i]} sits somewhere to the left of {N[j]}", lambda p, i=i, j=j: p[i] < p[j])
            elif abs(d) > 1 and w < .85: c = (f"{N[i]} does not sit next to {N[j]}", lambda p, i=i, j=j: abs(p[i] - p[j]) != 1)
            elif w > .85: c = (f"{N[i]} does not sit in seat {(o[i] + d) % 6 + 1}", lambda p, i=i, v=(o[i] + d) % 6: p[i] != v)
            else: continue
            Q = [p for p in R if c[1](p)]
            if len(Q) < len(R): R = Q; C.append(c[0])
        i = r.randrange(6); k = len(C); y = o[i] + 1; s = []; q = f"Six people sit in a row of six seats, numbered 1 to 6 from left to right: {', '.join(N)}. " + ". ".join(C) + f". In which seat does {N[i]} sit?"
    elif kind == "chain":      # sums, long and with larger numbers
        k = r.randint(16, 24)
        while True:
            a = v = r.randint(10, 99); t = str(a)
            for _ in range(k): b = r.randint(10, 99); g = r.choice("+-"); v += b if g == "+" else -b; t += f" {g} {b}"
            if 0 <= v <= 9: break
        q = f"What is {t}?"; y = v; s = [a % 10, b % 10]
    return dict(kind=kind, seed=seed, q=q + tasks.END, y=y, k=k, s=s)
def write(out, first, n, copies, limit, kinds):
    import room, gen
    room.rest(start=True); m, t = gen.load(); f = open(out, "a"); have = {(d["kind"], d["seed"]) for d in map(json.loads, open(out))}
    for i in range(first, first + n):
        for kind in kinds:
            if (kind, i) in have: continue
            room.rest(); d = hard(kind, i); t0 = time.time(); R = gen.ask(m, t, gen.chat(d["q"], True), copies, limit, i)
            f.write(json.dumps(dict(d, sec=round(time.time() - t0, 1), texts=[x[0] for x in R], words=[x[1] for x in R], ended=[x[2] for x in R])) + "\n"); f.flush()
def answer(x):
    """what the attempt says after its thinking: the last digit standing alone, None if there is none or the thinking never ended"""
    if "</think>" not in x: return None
    a = re.findall(r"(?<![\d.])\d(?![\d])", x.split("</think>")[-1]); return int(a[-1]) if a else None
if __name__ == "__main__": a = sys.argv; write(a[1], int(a[2]), int(a[3]), int(a[4]), int(a[5]), a[6:])
