"""H3-E1 exploratory mechanism checks (preregistration section 7; not scored).

  python experiments/h3e1_mechanism.py CONFIG    -> results/<namespace>/mechanism.json (refuses to overwrite)

1. Swap test (iterated arms): encode state x, replace the latent by the latent of another state y of the same domain,
   apply the ops; the fraction of answers equal to ops(y) (should be ~ the arm's accuracy on that split), and the
   fraction equal to ops(x) (should be ~0). Negative control: the same with no swap.
2. Slot ablation (H arms): zero slot k of the encoded workspace; accuracy drop per domain on T_iid.
3. Collapse: mean per-dimension variance of the latent across T_iid states, relative to the mean squared norm.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib.util  # noqa: E402

spec = importlib.util.spec_from_file_location("h3", Path(__file__).with_name("h3e1_hrlr.py"))
H3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(H3)
M, U, PAD = H3.M, H3.U, H3.PAD
LOOK = {U.state_key(d, s): s for d in U.DOMAINS for s in U.all_states(d)}


@torch.no_grad()
def answer_match(model, b, W0):
    W = W0
    for t in range(b["ops"].shape[1]):
        act = t < b["olen"]
        Wn = model.step(W, b["ops"][:, t].clamp(min=0))
        W = torch.where(act.view((-1,) + (1,) * (W.dim() - 1)), Wn, W)
    return model.decode(W).argmax(-1)


def full_ok(pred, ans):
    m = ans != -100
    return ((pred == ans) | ~m).all(1)


@torch.no_grad()
def swap_test(model, d, rng):
    n = len(d["olen"])
    idx = torch.arange(n)
    W = model.encode(d["st"], d["st"] == PAD)
    # partner: a random other item of the same domain
    perm = idx.clone()
    for dom in U.DOMAINS:
        s = torch.tensor(np.where(d["dom"] == dom)[0])
        if len(s):
            perm[s] = s[torch.tensor(rng.permutation(len(s)))]
    pred_swap = answer_match(model, d, W[perm])
    # target for the partner state with THIS item's ops: recompute by running the partner's answer? Use semantics.
    return pred_swap, perm


def main(cfgp):
    cfg = json.loads(Path(cfgp).read_text())
    torch.set_grad_enabled(False)
    torch.set_num_threads(cfg["threads"])
    D = H3.load_data(cfg)
    raw = U.build_splits(cfg["universe"], cfg["data_seed"])
    outdir = H3.ROOT / "results" / cfg["namespace"]
    outp = outdir / "mechanism.json"
    if outp.exists():
        raise SystemExit(f"refusing to overwrite {outp}")
    res = {}
    rng = np.random.default_rng(0)
    for f in sorted(outdir.glob("model_*.pt")):
        arm, seed = f.stem.split("_")[1], int(f.stem.split("_s")[-1])
        model = M.build(arm, len(H3.VOCAB), len(U.OPS), cfg["size"])
        model.load_state_dict(torch.load(f))
        model.eval()
        r = {}
        if model.kind == "iter":
            for split in ("T_iid", "T_xdom"):
                d, items = D[split], raw[split]
                pred, perm = swap_test(model, d, rng)
                # semantics: ops of item i applied to the state of item perm[i]
                tgt = []
                for i, j in enumerate(perm.tolist()):
                    dom = items[i]["domain"]
                    st = LOOK[items[j]["state"]]
                    a = list(U.canonical(dom, U.apply_ops(dom, st, items[i]["ops"])))
                    tgt.append(a + [-100] * (M.N_OUT - len(a)))
                tgt = torch.tensor(tgt)
                same_state = torch.tensor([items[i]["state"] == items[j]["state"] for i, j in enumerate(perm.tolist())])
                r[f"swap_{split}"] = {"follows_partner": float(full_ok(pred, tgt).float().mean()),
                                      "follows_original": float(full_ok(pred, d["ans"])[~same_state].float().mean()),
                                      "no_swap_acc": float(full_ok(answer_match(model, d, model.encode(d["st"], d["st"] == PAD)), d["ans"]).float().mean())}
            # A3 causal check 1, chain repair on 2-op items: (a) the latent after op 1 decodes to the right intermediate
            # state; (b) the answer when op 2 acts on the transition's own latent; (c) the answer when op 2 acts on the
            # ENCODER's latent of the true intermediate state (re-encoded in the item's own encoding).
            for split in ("T_xdom", "T_comp"):
                items = [x for x in raw[split] if len(x["ops"]) == 2 and x["tp_enc"] == x["enc"]]
                if not items:
                    continue
                dd = H3.tensorize(items)
                W0 = model.encode(dd["st"], dd["st"] == PAD)
                W1 = model.step(W0, dd["ops"][:, 0])
                mid = []
                for x in items:
                    dom = x["domain"]
                    a1 = list(U.canonical(dom, U.apply_ops(dom, LOOK[x["state"]], x["ops"][:1])))
                    mid.append(a1 + [-100] * (M.N_OUT - len(a1)))
                mid = torch.tensor(mid)
                Wenc = model.encode(dd["tp"], dd["tp"] == PAD)  # tokens_after_first: same encoding, true state
                r[f"chain_{split}"] = {
                    "n": len(items),
                    "step1_latent_decodes_intermediate": float(full_ok(model.decode(W1).argmax(-1), mid).float().mean()),
                    "encoder_latent_decodes_intermediate": float(full_ok(model.decode(Wenc).argmax(-1), mid).float().mean()),
                    "answer_via_transition_chain": float(full_ok(model.decode(model.step(W1, dd["ops"][:, 1])).argmax(-1), dd["ans"]).float().mean()),
                    "answer_via_reencoded_intermediate": float(full_ok(model.decode(model.step(Wenc, dd["ops"][:, 1])).argmax(-1), dd["ans"]).float().mean()),
                    "latent_gap": float(((model.flat(W1) - model.flat(Wenc)).pow(2).mean() / model.flat(Wenc).var(0).mean()))}
            # A3 causal check 2, op swap on 1-op T_iid items: give the op token o' instead of o; does the output follow o'?
            items = [x for x in raw["T_iid"] if len(x["ops"]) == 1]
            dd = H3.tensorize(items)
            W0 = model.encode(dd["st"], dd["st"] == PAD)
            ops_l = list(U.OPS)
            sw = torch.tensor([(int(o) + 1) % 4 for o in dd["ops"][:, 0]])
            tg = []
            for x, o2 in zip(items, sw.tolist()):
                dom = x["domain"]
                a2 = list(U.canonical(dom, U.apply_op(dom, LOOK[x["state"]], ops_l[o2])))
                tg.append(a2 + [-100] * (M.N_OUT - len(a2)))
            pred = model.decode(model.step(W0, sw)).argmax(-1)
            r["op_swap"] = {"follows_swapped_op": float(full_ok(pred, torch.tensor(tg)).float().mean()),
                            "follows_original_op": float(full_ok(pred, dd["ans"]).float().mean())}
            d = D["T_iid"]
            W = model.encode(d["st"], d["st"] == PAD)
            flat = model.flat(W)
            r["collapse_ratio"] = float(flat.var(0).mean() / (flat.pow(2).mean() + 1e-9))
            if W.dim() == 3:
                base = full_ok(answer_match(model, d, W), d["ans"])
                abl = {}
                for k in range(W.shape[1]):
                    W2 = W.clone()
                    W2[:, k] = 0
                    ok = full_ok(answer_match(model, d, W2), d["ans"])
                    abl[k] = {dom: float((base[d["dom"] == dom].float().mean() - ok[d["dom"] == dom].float().mean()))
                              for dom in U.DOMAINS}
                r["slot_ablation_drop"] = abl
        res[f"{arm}_s{seed}"] = r
        print(arm, seed, {k: v for k, v in r.items() if k != "slot_ablation_drop"}, flush=True)
    outp.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
