"""Questions with one digit as answer, to be answered at once (no steps written). make(kind, seed) -> dict: q text, y right digit, k how hard, s surface guesses (digits that can be copied without solving), g group (never split between fitting and testing)"""
import random
NAMES = "Ann Ben Cleo Dan Eva Finn Gus Hana Ida Jon Kim Leo Mia Ned Ola Pam Quin Rob Sue Tom".split()
THINGS = "lamp rope coin drum fork kite boat ring book shoe bell mask".split()
END = " Answer with one digit and nothing else."; WORDS = None
def cups(r):
    k = r.randint(1, 5); a = p = r.randint(1, 9); T = []
    for _ in range(k):
        x = p if r.random() < .6 else r.randint(1, 9); y = r.choice([i for i in range(1, 10) if i != x]); x, y = (x, y) if r.random() < .5 else (y, x); T.append(f"swap cups {x} and {y}"); p = y if p == x else x if p == y else p
    return f"Nine cups stand in a row, numbered 1 to 9. A ball lies under cup {a}. The cups' contents are exchanged in this order: " + ", then ".join(T) + ". Under which cup is the ball now?", p, k, [a, x, y], None
def sums(r):
    k = r.randint(2, 5)
    while True:
        a = s = r.randint(1, 9); t = str(a)
        for _ in range(k): b = r.randint(1, 9); g = r.choice("+-"); s += b if g == "+" else -b; t += f" {g} {b}"
        if 0 <= s <= 9: return f"What is {t}?", s, k, [a, b], None
def hops(r):
    k = r.randint(1, 4); N = r.sample(NAMES, 8); d = r.sample(range(1, 10), 8); L = [f"{N[i]}'s best friend is {N[(i + 1) % 8]}." for i in range(8)] + [f"{N[i]} lives in house {d[i]}." for i in range(8)]; r.shuffle(L); i = r.randrange(8)
    return " ".join(L) + " In which house lives " + "the best friend of " * k + N[i] + "?", d[(i + k) % 8], k, [d[i], d[(i + k - 1) % 8], d[(i + 1) % 8]], None
def count(r):
    k = r.randint(1, 9); T = r.sample(THINGS, 3); n = r.randint(4, 12); L = [T[0]] * k + [r.choice(T[1:]) for _ in range(n)]; r.shuffle(L)
    return "Here is a list: " + ", ".join(L) + f". How many times does the word {T[0]} occur in it?", k, k, [min(9, (k + n) // 2)], None
def last(r):
    a, b = r.randint(12, 99), r.randint(12, 99); return f"What is the last digit of {a} times {b}?", a * b % 10, 1, [a % 10, b % 10], f"{min(a % 10, b % 10)}x{max(a % 10, b % 10)}"
def place(r):
    L = r.sample(range(10, 1000), 9); k = L.index(max(L)) + 1; return "Here are nine numbers: " + ", ".join(map(str, L)) + ". At which place in this row, counted from the left, stands the largest number?", k, sorted(L)[-1] - sorted(L)[-2], [next(i for i, v in enumerate(L) if v > 499) + 1 if max(L) > 499 else 1], None
def letters(r):
    global WORDS
    if WORDS is None: WORDS = {n: [w for w in map(str.strip, open("/usr/share/dict/words")) if w.isalpha() and w.islower() and len(w) == n] for n in range(3, 10)}
    n = r.randint(3, 9); w = r.choice(WORDS[n]); return f"How many letters does the word \"{w}\" have?", n, n, [], w
def diff(r): y = r.randint(1, 9); a = r.randint(120, 999); return f"What is {a} minus {a - y}?", y, 1, [a % 10, (a - y) % 10], None
def ratio(r): y, b = r.randint(2, 9), r.randint(12, 899); return f"What is {y * b} divided by {b}?", y, 1, [int(str(y * b)[0]), int(str(b)[0])], None
def rest(r): b = r.randint(6, 9); y = r.randint(0, b - 1); a = b * r.randint(3, 99) + y; return f"What is the remainder when {a} is divided by {b}?", y, 1, [a % 10, b], None
def digit(r):
    L = [r.randint(1, 9) for _ in range(9)]; k = r.randint(1, 9); return "Here are nine digits: " + ", ".join(map(str, L)) + f". Which digit stands at place {k}, counted from the left?", L[k - 1], k, [L[0], L[-1], k], None
def above(r):
    n = r.randint(1, 8); L = [r.randint(51, 99) for _ in range(n)] + [r.randint(10, 49) for _ in range(9 - n)]; r.shuffle(L); return "Here are nine numbers: " + ", ".join(map(str, L)) + ". How many of them are larger than 50?", n, n, [], None
def near(r):
    N = r.sample(NAMES, 5); d = r.sample(range(1, 10), 5); k = r.randint(1, 2); L = [f"{N[i]}'s best friend is {N[(i + 1) % 5]}." for i in range(5)] + [f"{N[i]} lives in house {d[i]}." for i in range(5)]; r.shuffle(L); i = r.randrange(5)
    return " ".join(L) + " In which house lives " + "the best friend of " * k + N[i] + "?", d[(i + k) % 5], k, [d[i], d[(i + 1) % 5]], None
def place5(r):
    L = r.sample(range(10, 100), 5); k = L.index(max(L)) + 1; return "Here are five numbers: " + ", ".join(map(str, L)) + ". At which place in this row, counted from the left, stands the largest number?", k, 1, [next(i for i, v in enumerate(L) if v > 54) + 1 if max(L) > 54 else 1], None
KINDS = dict(cups=cups, sums=sums, hops=hops, count=count, last=last, place=place, letters=letters, diff=diff, ratio=ratio, rest=rest, digit=digit, above=above, near=near, place5=place5)
def make(kind, seed): q, y, k, s, g = KINDS[kind](random.Random(f"{kind}-{seed}")); return dict(kind=kind, seed=seed, q=q + END, y=y, k=k, s=s, g=g or q)
def several(kind, first, n, seen=()):
    """n questions with different texts, none of them in seen"""
    seen = set(seen); out = []; stop = first + 3 * n + 1000
    while len(out) < n:
        if first > stop: raise SystemExit(f"{kind}: not {n} different questions")
        d = make(kind, first); first += 1
        if d["q"] not in seen: seen.add(d["q"]); out.append(d)
    return out
if __name__ == "__main__":
    for t in KINDS: d = several(t, 900000, 200); print(t, d[0], "| seeds used", d[-1]["seed"] - 899999, "| commonest answer", max(sum(x["y"] == i for x in d) for i in range(10)) / 200, "| surface guesses right", [sum(x["y"] == x["s"][j] for x in d) / 200 for j in range(len(d[0]["s"]))])
