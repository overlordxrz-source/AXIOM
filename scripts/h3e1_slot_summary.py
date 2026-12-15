"""H3-E1 section 7 slot ablation summary (exploratory). Mean drop per slot, the number of slots whose single
ablation costs >= 0.5 accuracy, and the cross-domain correlation of the per-slot drop profiles (do the same slots
matter in every domain?). Writes results/H3E1/slot_ablation_summary.json (refuses to overwrite)."""
import json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
m = json.loads((ROOT / "results/H3E1/mechanism.json").read_text())
out = {}
for a in ["H", "H-TP"]:
    for s in range(1, 6):
        d = m[f"{a}_s{s}"]["slot_ablation_drop"]
        K = sorted(d, key=int)
        P = {dom: np.array([d[k][dom] for k in K]) for dom in ("arr", "bits", "graph")}
        out[f"{a}_s{s}"] = {"mean_drop": {k: round(float(v.mean()), 3) for k, v in P.items()},
                            "n_slots_drop_ge_0.5": {k: int((v >= 0.5).sum()) for k, v in P.items()},
                            "corr_arr_graph": round(float(np.corrcoef(P["arr"], P["graph"])[0, 1]), 3),
                            "corr_arr_bits": round(float(np.corrcoef(P["arr"], P["bits"])[0, 1]), 3)}
        print(a, s, out[f"{a}_s{s}"])
p = ROOT / "results/H3E1/slot_ablation_summary.json"
if p.exists():
    raise SystemExit("refusing to overwrite")
p.write_text(json.dumps(out, indent=1))
