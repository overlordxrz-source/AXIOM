# H3-E1 exploratory diagnostic: is the TP training loss (~1e-4) consistent with the large chain gap? Usage: python scripts/h3e1_gapcheck.py <repo-root>
import sys, json, importlib.util
from pathlib import Path
import numpy as np, torch
ROOT = Path(sys.argv[1]); sys.path.insert(0, str(ROOT))
spec = importlib.util.spec_from_file_location("h3", ROOT / "experiments/h3e1_hrlr.py"); H3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(H3)
M, U, PAD = H3.M, H3.U, H3.PAD
torch.set_grad_enabled(False); torch.set_num_threads(1)
cfg = json.loads((ROOT / "configs/h3e1.json").read_text())
raw = U.build_splits(cfg["universe"], cfg["data_seed"])
tr = [x for x in raw["train"] if len(x["ops"]) >= 1 and x["tp_enc"] == x["enc"]]
rng = np.random.default_rng(0)
mixed = [tr[i] for i in rng.choice(len(tr), 3000, replace=False)]
g1 = [x for x in tr if x["domain"] == "graph"][:3000]
xd = [x for x in raw["T_xdom"] if x["tp_enc"] == x["enc"]][:3000]
print("graph train items with >=1 op:", sum(x["domain"] == "graph" for x in tr), "of", len(tr))
print("T_xdom encodings:", {e: sum(x["enc"] == e for x in xd) for e in ("e1", "e2", "e3")},
      "graph-train encodings:", {e: sum(x["enc"] == e for x in g1) for e in ("e1", "e2", "e3")})
def err(model, items):
    d = H3.tensorize(items)
    W1 = model.step(model.encode(d["st"], d["st"] == PAD), d["ops"][:, 0])
    We = model.encode(d["tp"], d["tp"] == PAD)
    p, t = model.flat(W1), model.flat(We)
    return float((p - t).pow(2).mean()), float(t.var(0).mean())
for arm in ["H", "V", "H-TP", "V-TP"]:
    for s in [1, 2]:
        model = M.build(arm, len(H3.VOCAB), len(U.OPS), cfg["size"]); model.load_state_dict(torch.load(ROOT / f"results/H3E1/model_{arm}_s{s}.pt")); model.eval()
        mm, vm = err(model, mixed); mg, vg = err(model, g1); mx, vx = err(model, xd)
        print(f"{arm:5s} s{s}  mixed-train mse/var={mm/vm:.4f} (var {vm:.3f}) | graph-train mse/var_graph={mg/vg:.3f} mse/var_mixed={mg/vm:.4f} (var_graph {vg:.4f}) | T_xdom step1 mse/var_graph={mx/vx:.3f} mse/var_mixed={mx/vm:.4f}")
