import sys; sys.path.insert(0, "/Users/overlord/Projects/AXIOM/results/HOLE1_review/code"); from own_table import *
import itertools
from scipy import stats, optimize
o = build(); s = lambda a, I: S(o, a, I); IN = np.array(IN); OUT = np.array(OUT)
print("A. discordant cases in the 41")
for a, b in (("inner", "again"), ("inner", "lot"), ("inner", "words"), ("inner", "own"), ("lot", "again"), ("own", "again")):
    d = s(a, IN) - s(b, IN); p, m = int((d > 0).sum()), int((d < 0).sum()); print(f"  {a} only {p}, {b} only {m}; exact two-sided sign test over cases p = {stats.binomtest(p, p+m).pvalue if p+m else 1:.4f}; by kind", {k: int(d[K[IN] == k].sum()) for k in sorted(set(K[IN])) if d[K[IN] == k].sum()})
print("B. clusters: kinds / rules (versions) / calls")
call = {}
for p in P.values():
    for c in p["cases"]: call[c] = "_".join(p["id"].split("_")[1:])
G = np.array([call[c] for c in ALL])
def cr2free(d, g): return fmt(ci(d, g))
def boot(d, g, n=20000, seed=1):
    r = np.random.default_rng(seed); u = sorted(set(g)); S_ = np.array([d[g == k].sum() for k in u]); N = np.array([(g == k).sum() for k in u]); q = r.integers(0, len(u), (n, len(u))); m = S_[q].sum(1)/N[q].sum(1); return "%+.3f [%+.3f, %+.3f]" % (d.mean(), *np.quantile(m, (.025, .975)))
def flips(d, g):
    u = sorted(set(g)); T_ = np.array([d[g == k].sum() for k in u]); T_ = T_[np.abs(T_) > 0]; x = np.array(list(itertools.product((-1, 1), repeat=len(T_)))) @ T_; t = T_.sum(); return "one-sided %.4f, two-sided %.4f (%d of %d clusters not zero)" % ((x >= t - 1e-9).mean(), (np.abs(x) >= abs(t) - 1e-9).mean(), len(T_), len(u))
def equal(d, g): u = sorted(set(g)); m = np.array([d[g == k].mean() for k in u]); se = m.std(ddof=1)/len(u)**.5; q = T.ppf(.975, len(u)-1); return "%+.3f [%+.3f, %+.3f]" % (m.mean(), m.mean()-q*se, m.mean()+q*se)
for a, b in (("inner", "again"), ("inner", "lot"), ("inner", "words"), ("inner", "own")):
    d = s(a, IN) - s(b, IN); print(f" {a} less {b}: t by kind {fmt(ci(d, K[IN]))} | t by rule {fmt(ci(d, KV[IN]))} | t by call {fmt(ci(d, G[IN]))} | bootstrap of kinds {boot(d, K[IN])} | of rules {boot(d, KV[IN])} | every kind counts alike {equal(d, K[IN])} | sign flips of kinds {flips(d, K[IN])} | of rules {flips(d, KV[IN])}")
print("C. leaving out rules that cannot differ (cut next longest, cut again, queue comes back)")
J_ = np.array([c for c in IN if KV[c] not in ("cut|next longest", "cut|cut again", "queue|comes back")]); print("  cases left", len(J_), {a: round(s(a, J_).mean(), 2) for a in ARMS[:5]}, "gain over again", fmt(ci(s("inner", J_) - s("again", J_), K[J_])), "over lot", fmt(ci(s("inner", J_) - s("lot", J_), K[J_])))
print("D. lot without its own-note cells; all arms without own note taken together, in the 41")
L_ = np.array([c for c in IN if not VIEW[c, "lot"]]); print("  lot has the own note in", sum(VIEW[c, "lot"] for c in IN), "of 41, solved", int(sum(o[c, "lot"][0] == "solved" for c in IN if VIEW[c, "lot"])), "; words", sum(VIEW[c, "words"] for c in IN), "solved", int(sum(o[c, "words"][0] == "solved" for c in IN if VIEW[c, "words"])))
print("  lot without own note:", len(L_), "cases, inner", round(s("inner", L_).mean(), 3), "lot", round(s("lot", L_).mean(), 3), "gain", fmt(ci(s("inner", L_) - s("lot", L_), K[L_])), "again there", round(s("again", L_).mean(), 3))
pool = np.array([np.mean([o[c, a][0] == "solved" for a in ("again", "own", "lot", "words") if not VIEW[c, a]]) for c in IN]); print("  inner less mean of all arms without the own note:", fmt(ci(s("inner", IN) - pool, K[IN])), "mean of those", round(pool.mean(), 3)); d = s("inner", IN) - pool; print("     flips of kinds", flips(d, K[IN]))
print("E. between the two sets: gain(41) less gain(36)")
for b in ("again", "lot"):
    d = s("inner", ALL) - s(b, ALL); v = np.isin(ALL, IN).astype(float); X = np.column_stack([np.ones(len(ALL)), v]); w = np.linalg.lstsq(X, d, rcond=None)[0]; e = d - X @ w; M = np.linalg.inv(X.T @ X)
    for nm, g in (("kinds", K), ("rules", KV)):
        u = sorted(set(g)); B = sum(np.outer(X[g == k].T @ e[g == k], X[g == k].T @ e[g == k]) for k in u); se = (M @ B @ M)[1, 1]**.5*(len(u)/(len(u)-1))**.5; q = T.ppf(.975, len(u)-2); print(f"  less {b}, {nm}: {w[1]:+.3f} [{w[1]-q*se:+.3f}, {w[1]+q*se:+.3f}] p={2*T.sf(abs(w[1]/se), len(u)-2):.3f}")
print("F. gain in the 36 by rule"); 
for k in sorted(set(KV[OUT])): I = OUT[KV[OUT] == k]; print("  ", k, len(I), {a: int(s(a, I).sum()) for a in ARMS[:5]})
print("G. mixed logistic model: arm effects fixed, random intercept of rule and of rule x (arm), Laplace-free by quadrature over rule only + parametric bootstrap")
def mixed(I, arms, base, g):
    u = sorted(set(g[I])); gh, wh = np.polynomial.hermite_e.hermegauss(31); wh = wh/wh.sum(); Y = np.array([[s(a, I)[g[I] == k].sum() for a in arms] for k in u]); N = np.array([(g[I] == k).sum() for k in u])
    def nll(p):
        sd = np.exp(p[-1]); eta = np.array(list(p[:-1])); l = 0
        for i in range(len(u)):
            pr = 1/(1+np.exp(-(eta[None] + sd*gh[:, None]))); lk = np.exp((Y[i]*np.log(pr+1e-300) + (N[i]-Y[i])*np.log(1-pr+1e-300)).sum(1)); l += np.log((wh*lk).sum()+1e-300)
        return -l
    return nll, u, Y, N
arms = ["again", "own", "inner", "lot", "words"]; nll, u, Y, N = mixed(IN, arms, 0, KV); r = optimize.minimize(nll, [0]*5 + [.7], method="BFGS"); H_ = r.hess_inv; p = r.x
for b in ("again", "lot", "words", "own"):
    i, j = arms.index("inner"), arms.index(b); d = p[i] - p[j]; se = (H_[i, i] + H_[j, j] - 2*H_[i, j])**.5
    def restr(q, i=i, j=j): z = np.insert(q, i, 0.0); z[i] = z[j]; return nll(z)
    r0 = min((optimize.minimize(restr, np.delete(p, i) + e, method="BFGS") for e in (0, .2)), key=lambda z: z.fun); lr = 2*(r0.fun - r.fun); print(f"  inner against {b}: log odds {d:+.2f} +- {1.96*se:.2f}, likelihood ratio p = {stats.chi2.sf(max(lr, 0), 1):.4f} (spread of rules {np.exp(p[-1]):.1f}; ignores that the effect may differ by rule)")
print("H. other settling rules, 41 cases")
for nm, kw in (("closest (registered)", {}), ("any fitting rule right", dict(how="any")), ("first fitting rule", dict(how="first")), ("tolerance 1%", dict(tol=.01)), ("tolerance 2%, stop may bias", dict(tol=.02)), ("right within 3%", dict(right=.03)), ("right within 10%", dict(right=.10))):
    q = build(**kw); I = IN; f = lambda a: S(q, a, I); print(f"  {nm:28s}", {a: round(f(a).mean(), 2) for a in arms}, "gain", fmt(ci(f("inner") - f("again"), K[I])), "over lot", fmt(ci(f("inner") - f("lot"), K[I])))
print("I. by draw", {int(k): (int(s("again", IN[DR[IN] == k]).sum()), int(s("inner", IN[DR[IN] == k]).sum()), int(s("lot", IN[DR[IN] == k]).sum()), int((DR[IN] == k).sum())) for k in range(6)})
