"""own small runner: one process, own seeds, own stopping. usage: rerun.py NAME LIMIT_SECONDS (NAME: sample | solving | edge)"""
import sys, time, random, math, signal, builtins; sys.path.insert(0, "/Users/overlord/Projects/AXIOM/results/HOLE1_review/code"); from own_table import *
import heapq, bisect, itertools, collections, statistics
BAN = re.compile(r"\bimport\b|\bopen\b|\bexec\b|\beval\b|__|\bgetattr\b|\bsetattr\b|\bglobals\b|\blocals\b|\binput\b|\bos\b|\bsys\b|\bsubprocess\b|\bcompile\b")
COND = {"row": (.6, .35), "queue": (30, 60), "cut": (3, 1), "merge": (1400, 900), "news": (.4, .8), "stock": (2, 5), "order": (175, 50), "land": (350, 2000), "walk": (1/12, 1/5), "fund": (240, 400), "tank": (75, 48), "offers": (10, 3)}
class Late(Exception): pass
def late(*a): raise Late()
signal.signal(signal.SIGALRM, late)
def mean(code, c, seed, goal=None, tol=.015, target=.0025, cap=14):
    if BAN.search(code): return None
    ok = {k: getattr(builtins, k) for k in dir(builtins) if k in "abs all any bool dict divmod enumerate filter float frozenset int isinstance iter len list map max min next pow range reversed round set slice sorted str sum tuple zip ValueError IndexError StopIteration Exception KeyError ZeroDivisionError True False None".split()}
    env = dict(__builtins__=ok, heapq=heapq, math=math, bisect=bisect, itertools=itertools, collections=collections, deque=collections.deque, Counter=collections.Counter, defaultdict=collections.defaultdict, statistics=statistics, random=random)
    exec(code, env); v = []; t = time.process_time(); signal.alarm(60)
    try:
        while True:
            v.append(float(env["run"](random.Random(f"reviewer {seed} {len(v)}"), c))); n = len(v); m = sum(v)/n
            if n >= 5:
                se = statistics.stdev(v)/n**.5; rel = se/abs(m) if m else 0
                if rel < target or (goal and abs(m/goal - 1) > tol + 5*rel) or time.process_time() - t > cap: return m, rel, n
            elif time.process_time() - t > 3*cap: return m, None, n
    except Late: return (sum(v)/len(v), None, len(v)) if v else None
    except Exception as e: return "error " + repr(e)[:80]
    finally: signal.alarm(0)
where = lambda k: (lambda a, i: C[P[a]["cases"][int(i)]])(*k.split("|")[:2])
if __name__ == "__main__":
    name, limit = sys.argv[1], float(sys.argv[2]); B_ = [k for k, x in D.items() if "|" in k and x["status"] == "PROGRAM"]; ratio = lambda k: val(D[k], 0)/true(where(k)["kind"], where(k)["version"], "observed") - 1
    if name == "sample": Q = random.Random("reviewer sample").sample(sorted(B_), 110)
    elif name == "solving": o = build(); Q = sorted({f"{o[c, a][2]}|{o[c, a][3]}|{o[c, a][1]+1}" for c in IN for a in ("again", "inner", "lot", "own", "words") if o[c, a][1] is not None})
    else: Q = sorted(k for k in B_ if val(D[k], 0) is not None and .011 < abs(ratio(k)) < .024)
    t0 = time.time(); res = []; bad = 0; out = open(f"/Users/overlord/Projects/AXIOM/results/HOLE1_review/out/rerun_{name}.txt", "w"); kinds = collections.Counter()
    for k in Q:
        if time.time() - t0 > limit: print("stopped by the time limit", file=out); break
        c = where(k); kd, vv = c["kind"], c["version"]; g = true(kd, vv, "observed"); z = mean(D[k]["code"], COND[kd][0], k + "/0", goal=g); fit_mine = isinstance(z, tuple) and abs(z[0]/g - 1) <= .015; fit_theirs = val(D[k], 0) is not None and abs(ratio(k)) <= .015; sm = st_ = None; w = None
        if fit_mine or fit_theirs: a = true(kd, vv, "asked"); w = mean(D[k]["code"], COND[kd][1], k + "/1", target=.004); sm = isinstance(w, tuple) and abs(w[0]/a - 1) <= .05; st_ = val(D[k], 1) is not None and abs(val(D[k], 1)/a - 1) <= .05
        d = fit_mine != fit_theirs or (fit_mine and fit_theirs and sm != st_); bad += d; res.append(k); kinds[kd] += 1
        print(f"{'DIFFERENT ' if d else ''}{k} {kd}|{vv} mine {z if not isinstance(z, tuple) else '%+.2f%% (se %.2f%%, %d runs)' % (100*(z[0]/g-1), 100*(z[1] or 0), z[2])} theirs {'-' if val(D[k], 0) is None else '%+.2f%%' % (100*ratio(k))} | fits {fit_mine}/{fit_theirs} | asked " + (f"{100*(w[0]/a-1):+.2f}% / {'-' if val(D[k],1) is None else '%+.2f%%' % (100*(val(D[k],1)/a-1))}" if isinstance(w, tuple) else "-"), file=out, flush=True)
    print(f"{name}: programs {len(res)} of {len(Q)}, settled differently {bad}, kinds {dict(kinds)}, {time.time()-t0:.0f} s", file=out, flush=True)
