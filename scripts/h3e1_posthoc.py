"""H3-E1 post-hoc (EXPLORATORY, not preregistered): per-seed tables, comparisons among the no-TP arms, and a summary
of the A3 causal interventions. Reads results/H3E1/run_*.jsonl and mechanism.json; writes nothing unless --out.

Usage: .venv/bin/python scripts/h3e1_posthoc.py [--out results/H3E1/posthoc.json]
"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("h", ROOT / "experiments/h3e1_hrlr.py")
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)

cfg = json.loads((ROOT / "configs/h3e1.json").read_text())
R = h.load_runs(cfg)
PM = h.primary_masks(cfg)
SPL = ["T_iid", "T_enc", "T_comp", "T_len3", "T_xdom"]
ARMS = ["H", "H-TP", "V", "V-TP", "T"]
CPS = cfg["checkpoints"]


def acc(a, s, st, sp):
    return h.item_acc(R[(a, s)]["ckpt"][st]["acc"][sp], PM[sp]["mask"])


out = {"per_seed": {}, "seed_spread": {}, "exploratory_comparisons": {}, "mechanism": {}, "val_per_seed": {}}
print("== per-seed primary accuracy at 20,000 steps ==")
for a in ARMS:
    ss = sorted(s for (x, s) in R if x == a)
    out["per_seed"][a] = {str(s): {sp: round(acc(a, s, CPS[-1], sp), 3) for sp in SPL} for s in ss}
    out["val_per_seed"][a] = {str(s): round(R[(a, s)]["ckpt"][CPS[-1]]["acc"]["val"]["all"], 3) for s in ss}
    for s in ss:
        print(f"{a:5s} s{s}", out["per_seed"][a][str(s)], "val", out["val_per_seed"][a][str(s)])
    out["seed_spread"][a] = {sp: [round(min(acc(a, s, CPS[-1], sp) for s in ss), 3),
                                  round(max(acc(a, s, CPS[-1], sp) for s in ss), 3)] for sp in SPL}

print("\n== exploratory paired comparisons at 20,000 steps (not preregistered) ==")
pairs = [("V-TP", "T"), ("H-TP", "T"), ("V-TP", "H-TP"), ("V-TP", "V"), ("H-TP", "H")]
for a, b in pairs:
    for sp in SPL:
        d = [acc(a, s, CPS[-1], sp) - acc(b, s, CPS[-1], sp) for s in range(1, 6)]
        c = h.ci_of(d)
        out["exploratory_comparisons"][f"{a}>{b}|{sp}"] = c
        print(f"{a}>{b} {sp}: mean {c['mean']:+.3f} CI [{c['ci'][0]:+.3f},{c['ci'][1]:+.3f}] wins={c['wins']}")

print("\n== A3 causal interventions, mean over seeds [min, max] (all items, not primary subsets) ==")
M = json.loads((ROOT / "results/H3E1/mechanism.json").read_text())
KEYS = {"chain_T_xdom": ["step1_latent_decodes_intermediate", "encoder_latent_decodes_intermediate",
                         "answer_via_transition_chain", "answer_via_reencoded_intermediate", "latent_gap"],
        "chain_T_comp": ["step1_latent_decodes_intermediate", "encoder_latent_decodes_intermediate",
                         "answer_via_transition_chain", "answer_via_reencoded_intermediate", "latent_gap"],
        "op_swap": ["follows_swapped_op", "follows_original_op"],
        "swap_T_iid": ["follows_partner", "no_swap_acc"]}
for a in ["H", "H-TP", "V", "V-TP"]:
    out["mechanism"][a] = {}
    for blk, ks in KEYS.items():
        for k in ks:
            v = [M[f"{a}_s{s}"][blk][k] for s in range(1, 6)]
            out["mechanism"][a][f"{blk}.{k}"] = [round(float(np.mean(v)), 3), round(min(v), 3), round(max(v), 3)]
    for k, v in out["mechanism"][a].items():
        print(f"{a:5s} {k}: {v}")
    print()

if "--out" in sys.argv:
    p = ROOT / sys.argv[sys.argv.index("--out") + 1]
    if p.exists():
        raise SystemExit(f"refusing to overwrite {p}")
    p.write_text(json.dumps(out, indent=1))
    print("wrote", p)
