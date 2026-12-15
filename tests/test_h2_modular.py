"""H2-E1 topology operations: each does what its docstring says (density, no-op regrow, ablation semantics)."""
import torch

from axiom.h2 import modular as MM
from axiom.universe import ops as U


def _m(arm="B0"):
    torch.manual_seed(0)
    return MM.build(arm, len(U.vocab()))


def test_magnitude_prune_reaches_target_and_keeps_largest():
    m = _m("B1")
    MM.magnitude_prune(m, 0.5)
    for W, k in ((m.W1.weight, m.m1), (m.W2.weight, m.m2)):
        assert abs(float(k.mean()) - 0.5) < 1e-3
        assert float(W.abs()[k > 0].min()) >= float(W.abs()[k == 0].max())


def test_prune_regrow_keeps_density_and_moves_weights():
    m = _m("B3")
    g = torch.Generator().manual_seed(1)
    MM.init_sparse(m, 0.5, g)
    before = m.m1.clone()
    d0 = float(m.m1.mean())
    for by in (True, False):
        MM.prune_regrow(m, 0.1, g, by_magnitude=by)
        assert abs(float(m.m1.mean()) - d0) < 1e-6
    assert int((before != m.m1).sum()) > 0


def test_regrown_module_is_a_noop_and_zero_module_has_zero_utility():
    m = _m("B5")
    ids = torch.randint(0, len(U.vocab()), (64, 48))
    ans = torch.randint(0, 5, (64, 10))
    out0 = m(ids)
    MM.regrow_module(m, 3, torch.Generator().manual_seed(2))
    out1 = m(ids)
    # only module 3 changed, and its output weights are zero, so the function equals "module 3 ablated" before regrow
    assert torch.allclose(out1, m(ids, mod_off=[3]), atol=1e-6)
    u = MM.module_utility(m, ids, ans)
    assert abs(u[3]) < 1e-6 and len(u) == 8
    assert not torch.allclose(out0, out1)


def test_metaval_reserve_is_disjoint_from_training():
    cfg = {"held_pairs": [["s", "r"], ["t", "R"], ["r", "t"]], "n_train": 3000, "n_val": 300, "n_test": 300, "h2_metaval": True}
    S = U.build_splits(cfg, 0)
    look = {U.state_key(d, s): s for d in U.DOMAINS for s in U.all_states(d)}
    for k in ("train", "val", "T_iid", "T_enc", "T_comp", "T_len3", "T_xdom"):
        for x in S[k]:
            assert not (x["enc"] == "e2" and U.quarter_of(x["domain"], look[x["state"]]) == 3), k
            if x["tp_enc"] == "e2":
                assert U.quarter_of(x["domain"], look[x["state_after_first"]]) != 3, k
    assert all(x["enc"] == "e2" and U.quarter_of(x["domain"], look[x["state"]]) == 3 for x in S["metaval"])
