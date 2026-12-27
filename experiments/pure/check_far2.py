"""check_far2.py KEY_OF_WORLDS.json STATEMENTS.json OUT.json
Runs every check(T, p) on the 12 real worlds, on 12 sets of random permutations and on the 12 real worlds with their 361 places renamed at random
(all ties between buttons stay, for example which buttons commute, but there is no mixture of the two numbers any more).
STRUCTURE: true in every real world, false in every random one. MIXTURE: also false in every renamed one."""
import json, multiprocessing as mp, random, sys
B = "ABCD"; OK = {"itertools", "math", "collections", "functools"}
def real(k):
    p, u, v = k["p"], k["k"], k["m"]; d = pow(v - u, -1, p); T = {}
    for c in B:
        T[c] = [[None]*p for _ in range(p)]
        for a in range(p):
            for b in range(p):
                x, y = (a + u*b) % p, (a + v*b) % p
                if k["part"][c] == "x": x = k["T"][c][x]
                else: y = k["T"][c][y]
                n = (y - x)*d % p; T[c][a][b] = ((x - u*n) % p, n)
    return T
def rand(r, p=19):
    T = {}
    for c in B: z = [(a, b) for a in range(p) for b in range(p)]; r.shuffle(z); T[c] = [z[a*p:(a + 1)*p] for a in range(p)]
    return T
def rename(T, r, p=19):
    z = [(a, b) for a in range(p) for b in range(p)]; y = z[:]; r.shuffle(y); f = dict(zip(z, y)); U = {c: [[None]*p for _ in range(p)] for c in B}
    for c in B:
        for s in z: a, b = f[s]; U[c][a][b] = f[T[c][s[0]][s[1]]]
    return U
def one(code, Ts, q):
    import builtins
    def imp(n, *a, **k):
        if n.split(".")[0] not in OK: raise ImportError(n)
        return __import__(n, *a, **k)
    g = {"__builtins__": {k: v for k, v in vars(builtins).items() if k not in ("open", "exec", "eval", "input", "compile", "exit", "quit", "breakpoint")} | {"__import__": imp}}
    try:
        exec(code, g); f = g["check"]
        for T in Ts: q.put(bool(f(T, 19)))
    except BaseException as e: q.put("ERR " + repr(e)[:120])
def run(job):
    code, Ts = job; q = mp.Queue(); P = mp.Process(target=one, args=(code, Ts, q)); P.start(); out = []
    for _ in Ts:
        try: x = q.get(timeout=10)
        except Exception: out.append("SLOW"); break
        out.append(x)
        if isinstance(x, str): break
    P.kill(); P.join(); return out
def job(x):
    i, n, it = x; a, b, c = (run((it["code"], Z)) for Z in (R, N, M)); full = a == [True]*len(R)
    return dict(id=i, n=n, statement=it["statement"], code=it["code"], real=sum(x is True for x in a), random=sum(x is True for x in b), renamed=sum(x is True for x in c), err=[x for x in a + b + c if isinstance(x, str)][:1], structure=full and b == [False]*len(N), mixture=full and b == [False]*len(N) and c == [False]*len(M))
if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    mp.set_start_method("fork"); K = {k["world"]: k for k in json.load(open(sys.argv[1]))}; r = random.Random(7); R = [real(K[w]) for w in sorted(K)]; N = [rand(r) for _ in R]; M = [rename(T, r) for T in R]; S = json.load(open(sys.argv[2]))
    with ThreadPoolExecutor(3) as E: out = list(E.map(job, [(s["id"], n, it) for s in S for n, it in enumerate((s["r"] or {}).get("items", []))]))
    json.dump(out, open(sys.argv[3], "w"), ensure_ascii=False, indent=0); print(len(S), "calls,", len(out), "statements,", sum(bool(o["err"]) for o in out), "with errors,", sum(o["structure"] for o in out), "structure,", sum(o["mixture"] for o in out), "mixture")
