"""SHELF3: does a shelf that nobody wrote for us (the manuals that lie on this Mac) hold the rules that Haiku missed in HOLE1?
python3 shelf3.py passages | pick | prompts N | take FILE.. | read        (pages go to scratch, the picked passages to results/SHELF3)"""
import json, os, sys, re, glob, gzip, random, subprocess, hashlib; from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", d) for d in ("hole", "known")]; R = os.path.join(H, "..", "..", "results", "SHELF3", ""); O = os.path.join(H, "..", "..", "results", "HOLE1", "")
S = "/private/tmp/claude-501/s/723110316957/scratchpad/shelf3/"; os.makedirs(S, exist_ok=True)
# reserved fields of the project stay out (time, clock, games, geometry, records, text, symmetry, linear algebra), and file(1), magic(5): decided by page name and by the line NAME only
BAN = re.compile(r"\b(time|times|timer|date|dates|clock|calendar|cal|cron\w*|crontab|ntp\w*|chrony\w*|zone\w*|leap\w*|game\w*|chess|puzzle\w*|geometr\w*|polygon\w*|triangle\w*|record\w*|database\w*|text\w*|string\w*|unicode|utf\w*|word\w*|symmetr\w*|matri\w*|vector\w*|linear|lapack|blas|eigen\w*|magic|file type)\b", re.I)
SKIP = re.compile(r"^(xcb|X[A-Z]|gnutls_|EVP|OSSL|SSL|X509|i2d|d2i|BIO|libssh|magic|file\.)"); INFO = "assuan autosprintf gcrypt gdbm gettext gmp gnupg gnutls gpgme gpgrt ksba libidn2 libmicrohttpd libtasn1 libtool mpc mpfr wget fftw3".split()
def pages():
    for d in ("/usr/share/man", "/opt/homebrew/share/man"):
        for s in "134578":
            for f in sorted(glob.glob(f"{d}/man{s}/*")):
                if not SKIP.match(os.path.basename(f)): yield f
def one(f):
    try: t = subprocess.run(f"mandoc -T utf8 -O width=400 '{f}' 2>/dev/null | col -bx", shell=True, capture_output=True, timeout=60).stdout.decode("utf8", "replace")
    except subprocess.TimeoutExpired: return f, None
    m = re.search(r"\nNAME\n(.*?)\n\S", t, re.S); n = " ".join((m[1] if m else "").split()); return f, None if BAN.search(os.path.basename(f).split(".")[0].replace("-", " ").replace("_", " ") + " " + n) or not n else t
def cut(t, name):
    """paragraphs of running text, 40 to 170 words; a short one takes the next with it"""
    out, buf = [], ""
    for p in re.split(r"\n\s*\n", t):
        p = " ".join(p.split()); w = p.split()
        if len(w) < 8 or sum(x.isalpha() or x[:-1].isalpha() for x in w) < .7*len(w): continue
        buf = (buf + " " + p).strip()
        if len(buf.split()) >= 40: out.append(" ".join(buf.split()[:170])); buf = ""
    return [dict(src=name, text=x) for x in out]
def passages():
    F = list(pages()); seen, P, none = set(), [], 0
    with ThreadPoolExecutor(3) as e:
        for f, t in e.map(one, F):
            if t is None: none += 1; continue
            P += cut(t, "/".join(f.split("/")[-2:]))
    for n in INFO:
        for f in sorted(glob.glob(f"/opt/homebrew/share/info/{n}.info*")):
            if f.endswith(".png"): continue
            b = open(f, "rb").read(); b = gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b
            for node in b.decode("utf8", "replace").split("\x1f"):
                if not BAN.search(node.strip().split("\n")[0]): P += cut(node, "info/" + n)
    Q = []
    for p in P:
        k = hashlib.md5(re.sub(r"\W+", "", p["text"].lower())[:200].encode()).hexdigest()
        if k not in seen: seen.add(k); Q.append(p)
    json.dump(Q, open(S + "passages.json", "w"), ensure_ascii=False); print("pages", len(F), "left out or empty", none, "passages", len(P), "different", len(Q), "from", len({q["src"] for q in Q}), "sources")
def need():
    S0 = json.load(open(O + "stories.json")); C = json.load(open(O + "cases.json")); N = {(x["kind"], x["version"]): x["text"] for x in json.load(open(O + "far.json"))}; occ = {(c["kind"], c["version"]) for c in C}
    return S0, N, [(k, v) for k in S0 for v in S0[k]["rules"] if (k, v) in occ]
def pick():
    """for each of the 19 rules: the 5 passages nearest in words to the rule, the 5 nearest to its far note, the 5 nearest to a wording of the rule in the language of such manuals (queries.json, written before any search); 38 far notes and 30 passages by lot are mixed in"""
    from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer; import numpy as np
    P = json.load(open(S + "passages.json")); S0, N, W = need(); QQ = json.load(open(os.path.join(H, "queries.json"))); T = [p["text"] for p in P]; q = [S0[k]["rules"][v] for k, v in W] + [N[w] for w in W] + [QQ[" / ".join(w)] for w in W]; V = TfidfVectorizer(analyzer=stems, sublinear_tf=True).fit(T); M = (V.transform(q) @ V.transform(T).T).toarray(); r = random.Random(3); got = {}
    for i, w in enumerate(W + W + W):
        for j in np.argsort(-M[i])[:5]: got.setdefault(int(j), []).append([("rule", "note", "manual words")[i//len(W)], *w])
    lot = r.sample([j for j in range(len(P)) if j not in got], 30); I = [dict(sort="shelf", src=P[j]["src"], text=T[j], by=b) for j, b in got.items()] + [dict(sort="lot", src=P[j]["src"], text=T[j]) for j in lot] + [dict(sort="note", src=list(w), text=t) for w, t in N.items()]
    r.shuffle(I); json.dump(I, open(R + "items.json", "w"), ensure_ascii=False, indent=0); print("rules", len(W), "items", len(I), "of the shelf", len(got))
def rules():
    S0 = need()[0]; L = [(k, v) for k in S0 for v in S0[k]["rules"]]; r = random.Random(8); r.shuffle(L); return L, S0
ASK = """You get a list of rules and a list of short passages. The rules come from small stories (boats, logs, a beetle, a shop). The passages come from quite different fields: computers, cooking, law, anything.
For each passage say whether the thing it describes works by one of these rules, only with other actors. Be strict:
- WHOLE: somebody who had only this passage and the story could write down the rule, main clause complete, because the same thing is done here at the corresponding place.
- PART: a piece of the rule is there, but the deciding clause is missing or different.
- NONE: neither. Shared words, shared topic or a vague likeness are NONE. Most passages may be NONE; no number is expected.
Name the one rule that fits best (its number), or 0 with NONE. Do not use any tool except to write your answer. Do not look anything up.

RULES
{rules}

PASSAGES
{items}

Answer with one line for each passage and nothing else, in this form: passage number | rule number | WHOLE or PART or NONE | at most 12 words why
"""
def prompts(n=4, only=None, tag="a"):
    I = json.load(open(R + "items.json")); L, S0 = rules(); RU = "\n".join(f"{i+1}. (Place in the story: {S0[k]['unknown']}) Rule: {S0[k]['rules'][v]}" for i, (k, v) in enumerate(L)); J = [j for j in range(len(I)) if only is None or j in only]
    for b in range(n): open(S + f"ask_{tag}{b}.txt", "w").write(ASK.format(rules=RU, items="\n".join(f"[{j}] {I[j]['text']}" for j in J[b::n])))
    print(n, "prompts", [os.path.getsize(S + f"ask_{tag}{b}.txt") for b in range(n)], len(J), "passages")
def take(tag, files):
    D = {}
    for f in files:
        for m in re.finditer(r"^\W*(\d+)\W*\|\s*(\d+)\s*\|\s*(WHOLE|PART|NONE)\b[^|\n]*\|?(.*)$", open(f).read(), re.M): D[int(m[1])] = [int(m[2]), m[3], m[4].strip()]
    json.dump(D, open(R + f"judged_{tag}.json", "w"), ensure_ascii=False, indent=0); print(len(D), "judged")
def read():
    I = json.load(open(R + "items.json")); L, _ = rules(); W = need()[2]; A = {int(k): v for k, v in json.load(open(R + "judged_a.json")).items()}; B = {int(k): v for k, v in json.load(open(R + "judged_b.json")).items()} if os.path.exists(R + "judged_b.json") else None
    print("judged", len(A), "of", len(I)); g = lambda j, X: (tuple(L[X[j][0]-1]) if j in X and X[j][0] else None, X[j][1] if j in X else "missing")
    n = [j for j, x in enumerate(I) if x["sort"] == "note"]; ok = sum(g(j, A) == (tuple(I[j]["src"]), "WHOLE") for j in n); sib = sum(g(j, A)[1] == "WHOLE" and g(j, A)[0] != tuple(I[j]["src"]) for j in n); lot = sum(g(j, A)[1] == "WHOLE" for j, x in enumerate(I) if x["sort"] == "lot")
    good = ok >= 30 and lot <= 1; print(f"controls: far notes given their own rule as WHOLE {ok} of 38, another rule as WHOLE {sib}; passages by lot called WHOLE {lot} of 30 ->", "hold" if good else "DO NOT HOLD: nothing is read")
    for lab, f in (("first judge", lambda j: g(j, A)), ("both judges", lambda j: g(j, A) if B and g(j, B) == g(j, A) else (None, "NONE"))):
        if lab == "both judges" and B is None: continue
        c = {w: [j for j, x in enumerate(I) if x["sort"] == "shelf" and f(j) == (w, "WHOLE")] for w in W}; p = {w: [j for j, x in enumerate(I) if x["sort"] == "shelf" and f(j)[0] == w and f(j)[1] == "PART"] for w in W}; k = sum(bool(v) for v in c.values())
        print(f"{lab}: rules held WHOLE by at least one passage {k} of {len(W)}; only in PART {sum(bool(p[w]) and not c[w] for w in W)}")
        for w in W: print("   ", " / ".join(w), "| whole", [(j, I[j]["src"]) for j in c[w]], "| part", len(p[w]))
    if good and B is not None: print("->", "RICH: go on to the finder" if k >= 10 else "POOR: this way ends for this shelf" if k <= 4 else "IN BETWEEN: reported, no loop")
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "take": take(a[1], a[2:])
    elif a[0] == "prompts": prompts(int(a[1]))
    elif a[0] == "second": A = json.load(open(R + "judged_a.json")); I = json.load(open(R + "items.json")); y = {int(k) for k, v in A.items() if v[1] == "WHOLE"}; r = random.Random(5); prompts(1, y | set(r.sample([j for j in range(len(I)) if j not in y], min(len(y), 40))), "b")
    else: dict(passages=passages, pick=pick, read=read)[a[0]]()
