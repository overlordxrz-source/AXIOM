"""H3-E1b: why the TP loss destabilises HRLR (see research/preregistrations/H3E1b.md).

  python experiments/h3e1b_tp.py run CONFIG CELL SEED    -> results/H3E1b/run_<CELL>_s<SEED>.jsonl (no overwrite)
  python experiments/h3e1b_tp.py analyse CONFIG
Cells: C0 H lam0 | C1 H lam1 | C2 H lam0.1 | C3 H lam1 detach-encoder | C4 H lam1 EMA target | C5 H lam1 EMA normaliser
       C6 V lam1 | C7 V lam0
"""
from __future__ import annotations

import copy
import importlib.util
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
spec = importlib.util.spec_from_file_location("h3", ROOT / "experiments" / "h3e1_hrlr.py")
H3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(H3)
M, U, PAD = H3.M, H3.U, H3.PAD

CELLS = {"C0": ("H", 0.0, "base"), "C1": ("H", 1.0, "base"), "C2": ("H", 0.1, "base"), "C3": ("H", 1.0, "detach_enc"),
         "C4": ("H", 1.0, "ema_target"), "C5": ("H", 1.0, "ema_norm"), "C6": ("V", 1.0, "base"), "C7": ("V", 0.0, "base")}
DIAG_STEPS = (250, 500, 1000, 2000, 4000)


def tp_term(model, b, variant, ema_model, state):
    sel = (b["olen"] > 0) & b["tp_ok"]
    if not sel.any():
        return torch.zeros(())
    st, sp = b["st"][sel], b["st"][sel] == PAD
    W = model.encode(st, sp)
    if variant == "detach_enc":
        W = W.detach()
    pred = model.step(W, b["ops"][sel, 0])
    with torch.no_grad():
        src = ema_model if variant == "ema_target" else model
        tgt = src.encode(b["tp"][sel], b["tp"][sel] == PAD)
    p, t = model.flat(pred), model.flat(tgt)
    var = t.var(0).mean().detach()
    if variant == "ema_norm":
        state["var"] = var if state.get("var") is None else 0.99 * state["var"] + 0.01 * var
        var = state["var"]
    state["last_var"] = float(var)
    return F.mse_loss(p, t) / (var + 1e-6)


def enc_grad(model, loss):
    ps = [p for p in model.enc.parameters()]
    g = torch.autograd.grad(loss, ps, retain_graph=True, allow_unused=True)
    return torch.cat([(x if x is not None else torch.zeros_like(p)).flatten() for x, p in zip(g, ps)])


def run(cfg, cell, seed):
    out_dir = ROOT / "results" / cfg["namespace_b"]
    out_dir.mkdir(parents=True, exist_ok=True)
    f = out_dir / f"run_{cell}_s{seed}.jsonl"
    if f.exists():
        raise SystemExit(f"refusing to overwrite {f}")
    arm_cls, lam, variant = CELLS[cell]
    torch.manual_seed(seed)
    torch.set_num_threads(cfg["threads"])
    D = H3.load_data(cfg)
    PM = H3.primary_masks(cfg)
    model = M.build(arm_cls, len(H3.VOCAB), len(U.OPS), cfg["size"])
    ema = copy.deepcopy(model) if variant == "ema_target" else None
    opt = torch.optim.AdamW(model.parameters(), lr=cfg["b_lr"], weight_decay=cfg["wd"])
    g = torch.Generator().manual_seed(seed)
    n = len(D["train"]["olen"])
    commit, dirty = H3.git_state()
    meta = {"cell": cell, "arm": arm_cls, "lam": lam, "variant": variant, "seed": seed, "lr": cfg["b_lr"], "commit": commit,
            "dirty": dirty}
    state, cpu0 = {}, time.process_time()
    with f.open("a") as fh:
        for step in range(1, max(cfg["b_checkpoints"]) + 1):
            for pg in opt.param_groups:
                pg["lr"] = cfg["b_lr"] * min(1.0, step / cfg["warmup"])
            b = H3.take(D["train"], torch.randint(0, n, (cfg["batch"],), generator=g))
            lg = H3.logits_of(model, b)
            ce = F.cross_entropy(lg.reshape(-1, M.N_CLS), b["ans"].reshape(-1), ignore_index=-100)
            tp = tp_term(model, b, variant, ema, state) if lam > 0 else torch.zeros(())
            if step in DIAG_STEPS and lam > 0:
                gc, gt = enc_grad(model, ce), enc_grad(model, tp)
                fh.write(json.dumps({**meta, "diag_step": step, "cos_ce_tp_enc": float(F.cosine_similarity(gc, gt, 0)),
                                     "norm_ce": float(gc.norm()), "norm_tp": float(gt.norm()), "tp": float(tp),
                                     "var_den": state.get("last_var")}) + "\n")
            loss = ce + lam * tp
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            if ema is not None:
                with torch.no_grad():
                    for pe, pm in zip(ema.parameters(), model.parameters()):
                        pe.mul_(0.99).add_(pm, alpha=0.01)
            if not math.isfinite(float(loss.detach())):
                fh.write(json.dumps({**meta, "diverged": True, "step": step}) + "\n")
                return
            if step in cfg["b_checkpoints"]:
                acc = {k: H3.exact(model, D[k]) for k in ("val", "T_comp", "T_len3")}
                rec = {**meta, "step": step, "cpu_s": time.process_time() - cpu0, "val_ce": H3.val_ce(model, D["val"]),
                       "val": acc["val"]["all"],
                       "T_comp_primary": H3.item_acc(acc["T_comp"], PM["T_comp"]["mask"]),
                       "T_len3_primary": H3.item_acc(acc["T_len3"], PM["T_len3"]["mask"])}
                fh.write(json.dumps(rec) + "\n")
                fh.flush()
                print(cell, seed, step, round(rec["val"], 3), flush=True)


def analyse(cfg):
    rows = {}
    for f in sorted((ROOT / "results" / cfg["namespace_b"]).glob("run_*.jsonl")):
        rs = [json.loads(x) for x in f.read_text().splitlines()]
        rows[(rs[0]["cell"], rs[0]["seed"])] = rs
    last = max(cfg["b_checkpoints"])
    out = {"cells": {}}
    for c in CELLS:
        seeds = sorted(s for (x, s) in rows if x == c)
        fin = {s: next((r for r in rows[(c, s)] if r.get("step") == last and "val" in r), None) for s in seeds}
        fails = sum(1 for s in seeds if fin[s] is None or fin[s]["val"] < 0.90)

        def first90(s):
            for r in rows[(c, s)]:
                if "val" in r and r["val"] >= 0.90:
                    return r["step"]
            return None
        diag = [r for s in seeds for r in rows[(c, s)] if "diag_step" in r and r["diag_step"] <= 1000]
        out["cells"][c] = {"n": len(seeds), "fails": fails, "first_ge_0.9": {s: first90(s) for s in seeds},
                           "val_final": [fin[s]["val"] if fin[s] else None for s in seeds],
                           "T_comp_primary": float(np.mean([fin[s]["T_comp_primary"] for s in seeds if fin[s]])) if seeds else None,
                           "T_len3_primary": float(np.mean([fin[s]["T_len3_primary"] for s in seeds if fin[s]])) if seeds else None,
                           "cos_ce_tp_enc_early": float(np.mean([r["cos_ce_tp_enc"] for r in diag])) if diag else None}
    C = out["cells"]
    f0 = C["C0"]["fails"]
    rep = C["C1"]["fails"] >= f0 + 2
    impl = lambda c: rep and C[c]["fails"] <= f0 + 1  # noqa: E731
    out["predictions"] = {"B1": rep, "B2": impl("C3") if rep else "NOT SCORED (no replication)",
                          "B3": impl("C4") if rep else "NOT SCORED", "B4": impl("C5") if rep else "NOT SCORED",
                          "B5": C["C2"]["fails"] <= f0 + 1,
                          "B6": (C["C1"]["cos_ce_tp_enc_early"] or 0) < 0,
                          "B7": C["C6"]["fails"] <= C["C7"]["fails"] + 1}
    p = ROOT / "results" / cfg["namespace_b"] / "summary.json"
    if p.exists():
        raise SystemExit(f"refusing to overwrite {p}")
    p.write_text(json.dumps(out, indent=1))
    for c, v in C.items():
        print(c, CELLS[c], "fails", v["fails"], "/", v["n"], "val", v["val_final"], "comp", v["T_comp_primary"], "len3",
              v["T_len3_primary"], "cos", v["cos_ce_tp_enc_early"])
    print(out["predictions"])


if __name__ == "__main__":
    cmd, cfg = sys.argv[1], json.loads(Path(sys.argv[2]).read_text())
    if cmd == "run":
        run(cfg, sys.argv[3], int(sys.argv[4]))
    else:
        analyse(cfg)
