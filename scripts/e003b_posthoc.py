"""E003b post hoc diagnostics (NOT preregistered; added after REVIEW_003b, caveat 8). Reads results/E003b/raw_*.jsonl,
writes results/E003b_posthoc/posthoc.json. Contents:
  - CMS CPU at 0 conflicts (all configurations)
  - same-solver handover ratio: CPU of CMS(X1f flags) on the Pse-recovered XORs + residual / CPU of X1f on the
    original file, per stratum (process start, parse and the CMS pipeline are common to both runs, so they largely
    cancel); plus X1f median conflicts
  - Q4 Spearman (X1 conflicts vs g), pooled over bins >= 1e3 and per bin, with bootstrap CIs
  - Q2 monotonicity violations counted over distinct series (g = 0 counted once per V)
usage: .venv/bin/python scripts/e003b_posthoc.py
"""
import json, math, random, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
import e003b_hidden_structure as E  # noqa: E402

recs = [json.loads(l) for f in sorted(Path("results/E003b").glob("raw_*.jsonl")) for l in f.open()]
cfg = json.load(open("configs/e003b.json"))
out = {}
z = [x["cpu_s"] for r in recs for x in r["cms"].values() if (x["conflicts"] or 0) == 0]
zs = sorted(z)
out["cms_cpu_at_0_conflicts"] = {"n": len(z), "median": st.median(z), "p10": zs[len(zs) // 10], "p90": zs[9 * len(zs) // 10]}
H = {}
for r in recs:
    b = E.bin_of(E.hardness(r))
    H.setdefault((r["mode"], r["g"], b), []).append(r)
hand = {}
for (mode, g, b), rs in sorted(H.items()):
    if len(rs) < cfg["min_stratum"]:
        continue
    cx = sum(r["probes"]["Pse"]["cms_x"]["cpu_s"] for r in rs)
    x1f = sum(r["cms"]["X1f"]["cpu_s"] for r in rs)
    hand[f"{mode}|{g}|{E.BIN_NAMES[b]}"] = {"n": len(rs), "CMSx_over_X1f": cx / x1f,
        "mean_saving_s": (x1f - cx) / len(rs), "X1f_median_conflicts": st.median(r["cms"]["X1f"]["conflicts"] or 0 for r in rs)}
brng = random.Random(11)
for key, v in hand.items():  # stratified bootstrap by (rho, V) cell, 2000 resamples; median per-instance ratio
    mode, g, bname = key.split("|")
    rs = H[(mode, int(g), E.BIN_NAMES.index(bname))]
    cells = {}
    for r in rs:
        cells.setdefault((r["rho"], r["V"]), []).append((r["probes"]["Pse"]["cms_x"]["cpu_s"], r["cms"]["X1f"]["cpu_s"]))
    bs = []
    for _ in range(2000):
        sx = sy = 0.0
        for c in cells.values():
            for _ in c:
                x, y = c[brng.randrange(len(c))]
                sx += x; sy += y
        bs.append(sx / sy)
    bs.sort()
    v["CI"] = [bs[50], bs[1949]]
    v["median_instance_ratio"] = st.median(r["probes"]["Pse"]["cms_x"]["cpu_s"] / r["cms"]["X1f"]["cpu_s"] for r in rs)
out["handover"] = hand
pc = sorted(r["probes"]["Pse"]["probe_s"] + r["probes"]["Pse"]["gauss_s"] + r["probes"]["Pse"]["cert_s"] for r in recs)
po = sorted(r["probes"]["Pse"]["probe_ops"] + r["probes"]["Pse"]["gauss_ops"] for r in recs)
out["Pseg_cost"] = {"cpu_median_s": st.median(pc), "cpu_max_s": pc[-1], "ops_median": st.median(po), "ops_max": po[-1]}
out["guard_branch_reached"] = sum(1 for r in recs if r["probes"]["Pse"]["consistent"])
rng = random.Random(7)
def sp_ci(rs):
    est = E.spearman([r["cms"]["X1"]["conflicts"] or 0 for r in rs], [r["g"] for r in rs])
    bs = []
    for _ in range(1000):
        s = [rs[rng.randrange(len(rs))] for _ in rs]
        v = E.spearman([r["cms"]["X1"]["conflicts"] or 0 for r in s], [r["g"] for r in s])
        if not math.isnan(v):
            bs.append(v)
    bs.sort()
    return [est, bs[int(0.025 * len(bs))], bs[int(0.975 * len(bs)) - 1]]
q4 = {}
for mode in cfg["modes"]:
    rs = [r for r in recs if r["mode"] in (mode, "none")]
    q4[mode] = {"pooled_bins_ge_1e3": sp_ci([r for r in rs if E.bin_of(E.hardness(r)) >= 2])}
    for b in (2, 3, 4):
        q4[mode][E.BIN_NAMES[b]] = sp_ci([r for r in rs if E.bin_of(E.hardness(r)) == b])
out["Q4_spearman"] = q4
viol, tot = [], 0
for V in cfg["V"]:
    for mode in ["none"] + cfg["modes"]:
        for g in ([0] if mode == "none" else cfg["g"]):
            med = [st.median(min(E.hardness(r), 1e9) for r in recs if r["mode"] == mode and r["g"] == g and r["V"] == V and r["rho"] == rho) for rho in (0.15, 0.4, 1.0)]
            tot += 1
            if not (med[0] <= med[1] <= med[2]):
                viol.append([mode, g, V, med])
out["Q2_violations"] = {"violations": len(viol), "distinct_series": tot, "list": viol}
Path("results/E003b_posthoc").mkdir(exist_ok=True)
Path("results/E003b_posthoc/posthoc.json").write_text(json.dumps(out, indent=1))
print(json.dumps({"Pseg_cost": out["Pseg_cost"], "guard_branch_reached": out["guard_branch_reached"], "floor": out["cms_cpu_at_0_conflicts"], "Q2": [len(viol), tot], "Q4": q4}, indent=1))
for k, v in hand.items():
    if v["CI"][1] < 1 or v["CMSx_over_X1f"] < 0.9:
        print(f"{k:22s} n {v['n']:3d} CMSx/X1f {v['CMSx_over_X1f']:.3f} [{v['CI'][0]:.3f}, {v['CI'][1]:.3f}] median {v['median_instance_ratio']:.2f} saving {1000 * v['mean_saving_s']:.1f} ms")
