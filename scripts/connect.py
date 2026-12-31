"""Connections between pieces of work: what is closed, what came nearest, what is linked to it, what is open and what each open question needs.
Used by recall.py (before, links, open, unlocks, precommit). Made 31 December 2026; measured in results/CONTEXT1/READING.md.
Links are read from the notes themselves (one note names another), so nobody has to keep them. Only research/MAP.jsonl is written by hand,
and every line of it carries a quote that `recall.py check` looks up in its source."""
import collections, json, math, os, re

MAP = "research/MAP.jsonl"
DEAD = ("stopped", "closed", "void")
WORKS = ("yes", "partly", "done", "done, exploratory")


def stem(t):
    return [re.sub(r"(ing|ed|es|s)$", "", w) for w in re.findall(r"[a-z0-9-]{3,}", t.lower())]


class Work:
    """all experiments with their notes; `read(path)` gives a file's text, so that a test can hand in the state of an earlier day"""

    def __init__(self, rows, read, stop=()):
        self.rows, self.stop = {d["id"]: d for d in rows}, set(stop)
        self.short = {i: stem(" ".join([i, *d["also"], d["question"], d["tried"], d["outcome"], d["supplied"]])) for i, d in self.rows.items()}
        self.raw = {i: "\n".join(read(f) for f in dict.fromkeys([d["file"], d.get("review"), f"research/preregistrations/{i}.md"]) if f) for i, d in self.rows.items()}
        self.full = {i: stem(t) for i, t in self.raw.items()}
        self.name = {v: i for i in self.rows if len(i) >= 3 for v in (i, i.upper())}
        self.rx = re.compile(r"(?<![A-Za-z0-9_])(" + "|".join(map(re.escape, sorted(self.name, key=len, reverse=True))) + r")(?![A-Za-z0-9])") if self.name else re.compile(r"(?!)")
        self.says = {i: self.names(t) - {i} for i, t in self.raw.items()}
        self.near = collections.defaultdict(set)
        for i, s in self.says.items():
            for j in s:
                self.near[i].add(j)
                self.near[j].add(i)

    def names(self, text):
        return {self.name[m] for m in self.rx.findall(text)}

    def by_index(self, q):
        """rare words count more; over the one-line descriptions (this is what `tried` does)"""
        want, n = set(stem(q)), len(self.rows)
        df = collections.Counter(w for b in self.short.values() for w in set(b))
        return self.order({i: sum(math.log(1 + n / df[w]) for w in want & set(b)) for i, b in self.short.items()})

    def by_notes(self, q, k=1.2, b=.6):
        want, n = set(stem(q)) - self.stop, len(self.rows)
        tf = {i: collections.Counter(t) for i, t in self.full.items()}
        df = {w: sum(w in c for c in tf.values()) for w in want}
        mean = sum(map(len, self.full.values())) / max(n, 1) + 1
        return self.order({i: sum(math.log(1 + (n - df[w] + .5) / (df[w] + .5)) * c[w] * (k + 1) / (c[w] + k * (1 - b + b * len(self.full[i]) / mean)) for w in want if c[w]) for i, c in tf.items()})

    @staticmethod
    def order(score):
        return [i for i in sorted(score, key=lambda i: (-score[i], i)) if score[i] > 0]

    @staticmethod
    def join(*lists):
        s = collections.Counter()
        for l in lists:
            for r, i in enumerate(l):
                s[i] += 1 / (20 + r)
        return [i for i, _ in s.most_common()]

    def linked(self, top):
        s = collections.Counter()
        for r, i in enumerate(top):
            for j in self.near[i]:
                s[j] += 1 / (5 + r) / math.log(3 + len(self.near[j]))
        return [i for i, _ in s.most_common()]

    def nearest(self, q):
        own = self.join(self.by_index(q), self.by_notes(q))
        return self.join(own, self.linked(own[:8]))


def mentions(text, name):
    """is this name written there as a name: whole and with its own capitals"""
    return bool(re.search(r"(?<![A-Za-z0-9_])" + re.escape(name) + r"(?![A-Za-z0-9_])", text))


def reasons(text):
    """what a note says about each work it names under 'Also near: NAME (why); NAME (why)', and the names on its line 'Nearest tried'"""
    return {m[1]: m[2] for l in re.findall(r"^\W*Also near:(.*)$", text, re.M | re.I) for m in re.finditer(r"([A-Za-z0-9_/]+)\s*\(([^()]{8,})\)", l)}


def nearest_lines(entries, q, most):
    """map lines by rare common words; a line's own list `near` is not used, only its words"""
    text = {n: set(stem(" ".join(str(e.get(k, "")) for k in ("name", "what", "why", "words", "gives")))) for n, e in enumerate(entries)}
    df = collections.Counter(w for t in text.values() for w in t)
    want = set(stem(q))
    score = {n: sum(math.log(1 + len(entries) / df[w]) for w in want & t) / math.sqrt(len(t) + 1) for n, t in text.items()}
    return [entries[n] for n in sorted(score, key=lambda n: -score[n]) if score[n] > 0][:most]


def state(e, rows, closed):
    """READY, WAITS or BLOCKED for an open question, with what is missing; a need is an experiment that must hold, one that must be done, a closed line, or words"""
    miss, block = [], []
    for n in e["needs"]:
        if n.startswith("done:"):  # must be finished, whatever came out
            if rows.get(n[5:], {}).get("status", "not run") in ("not run", "open"):
                miss.append(n[5:] + " finished")
        elif n in closed or rows.get(n, {}).get("status") in DEAD:
            block.append(n)
        elif n in rows:
            if rows[n]["status"] not in WORKS:
                miss.append(f"{n} ({rows[n]['status']})")
        else:
            miss.append(n)
    return ("BLOCKED by closed: " + ", ".join(block)) if block else ("WAITS for: " + "; ".join(miss)) if miss else "READY"
