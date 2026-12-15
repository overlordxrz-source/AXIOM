"""H3-E1 note C1 / amendments A1.2 and A2.5: is T_xdom informative about transfer?

T_xdom is informative if AT LEAST ONE ceiling run (H or T, trained WITH graph 2-op words, configs/h3e1_ceiling.json)
reaches >= 0.8 on the T_xdom primary subset at its final checkpoint. Primary subset = same definition as the main
grid (H3.primary_masks), applied to the ceiling config's own T_xdom sample (a different draw from the same
distribution, because the flag changes the RNG path). If informative, Q5/Q6/Q11 stand as scored in summary.json;
otherwise they become NOT TESTED. Writes results/H3E1/summary_ceiling.json (refuses to overwrite).
Written and committed BEFORE the ceiling runs finished."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("h", ROOT / "experiments/h3e1_hrlr.py")
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
ccfg = json.loads((ROOT / "configs/h3e1_ceiling.json").read_text())
PM = h.primary_masks(ccfg)["T_xdom"]
R = h.load_runs(ccfg)
last = max(ccfg["checkpoints"])
acc = {f"{a}_s{s}": {"T_xdom_primary": h.item_acc(v["ckpt"][last]["acc"]["T_xdom"], PM["mask"]),
                     "T_xdom_all": v["ckpt"][last]["acc"]["T_xdom"]["all"], "T_iid": v["ckpt"][last]["acc"]["T_iid"]["all"],
                     "final": bool(v["final"]), "diverged": v["diverged"]} for (a, s), v in R.items()}
informative = any(x["T_xdom_primary"] >= 0.8 for x in acc.values())
S = json.loads((ROOT / "results/H3E1/summary.json").read_text())["predictions"]
res = {"ceiling_runs": acc, "primary_n": int(PM["mask"].sum()), "informative_threshold": 0.8,
       "T_xdom_informative": informative,
       "predictions": {q: (S[q] if informative else "NOT TESTED") for q in ("Q5", "Q6", "Q11")},
       "rule": "at least one ceiling run >= 0.8 on the T_xdom primary subset (note C1)"}
p = ROOT / "results/H3E1/summary_ceiling.json"
if p.exists():
    raise SystemExit(f"refusing to overwrite {p}")
p.write_text(json.dumps(res, indent=1))
print(json.dumps(res, indent=1))
