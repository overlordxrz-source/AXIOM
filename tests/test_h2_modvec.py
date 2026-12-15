"""H2-E1 v2 substrate tests: the maskable encoder layer equals torch's pre-norm TransformerEncoderLayer (positive
control that the substrate is H3-E1's V-TP); ablation changes the output (negative control); a regrown module is an
exact no-op; pruning reaches its density; prune/regrow keeps density; sparse arms match B0's non-zero count."""
import torch
import torch.nn as nn

from axiom.h2 import modvec as MV

SIZE = {"d": 64, "D": 128, "hid": 192, "enc_layers": 2, "ff": 128, "n_mod": 8}


def _x(B=6, L=12, nv=40):
    g = torch.Generator().manual_seed(0)
    ids = torch.randint(1, nv, (B, L), generator=g)
    pad = torch.zeros(B, L, dtype=torch.bool)
    pad[:, 9:] = True
    return ids, pad


def test_layer_equals_torch_prenorm_layer():
    torch.manual_seed(0)
    lay = MV.ModLayer(64, 128, 8)
    ref = nn.TransformerEncoderLayer(64, 4, 128, dropout=0.0, batch_first=True, norm_first=True)
    ref.self_attn.load_state_dict(lay.att.state_dict())
    ref.norm1.load_state_dict(lay.ln1.state_dict()); ref.norm2.load_state_dict(lay.ln2.state_dict())
    ref.linear1.load_state_dict(lay.W1.state_dict()); ref.linear2.load_state_dict(lay.W2.state_dict())
    ref.eval(); lay.eval()
    x = torch.randn(5, 10, 64)
    pad = torch.zeros(5, 10, dtype=torch.bool); pad[:, 7:] = True
    with torch.no_grad():
        a, b = lay(x, pad), ref(x, src_key_padding_mask=pad)
    assert torch.allclose(a[~pad], b[~pad], atol=1e-5)


def test_ablation_changes_output_and_restores():
    torch.manual_seed(1)
    m = MV.build("B5", 40, 4, SIZE).eval()
    ids, pad = _x()
    with torch.no_grad():
        z0 = m.encode(ids, pad)
        m.set_off([(0, 3)]); z1 = m.encode(ids, pad)
        m.set_off([]); z2 = m.encode(ids, pad)
    assert not torch.allclose(z0, z1)
    assert torch.equal(z0, z2)


def test_regrown_module_is_noop_and_has_zero_utility():
    torch.manual_seed(2)
    m = MV.build("B5", 40, 4, SIZE).eval()
    ids, pad = _x()
    MV.regrow_module(m, (1, 5), torch.Generator().manual_seed(3))
    with torch.no_grad():
        z0 = m.encode(ids, pad)
        m.set_off([(1, 5)]); z1 = m.encode(ids, pad); m.set_off([])
    assert torch.allclose(z0, z1, atol=1e-6)
    U = MV.module_utility(m, lambda mm: float(mm.encode(ids, pad).sum()))
    assert abs(U[(1, 5)]) < 1e-3 and max(abs(v) for v in U.values()) > 1e-3


def test_pruning_density_and_nonzero_match():
    torch.manual_seed(4)
    b0 = MV.build("B0", 40, 4, SIZE)
    b1 = MV.build("B1", 40, 4, SIZE)
    MV.magnitude_prune(b1, 0.5)
    for W, mk in b1.masked():
        assert abs(float(mk.mean()) - 0.5) < 1e-3
        kept = W.abs()[mk > 0].min(); dropped = W.abs()[mk == 0].max()
        assert kept >= dropped
    # the extra FF biases (2 x 128) are the only non-zero difference from B0
    assert b1.nonzero() - b0.nonzero() == 2 * 128


def test_prune_regrow_keeps_density():
    torch.manual_seed(5)
    m = MV.build("B3", 40, 4, SIZE)
    g = torch.Generator().manual_seed(6)
    MV.init_sparse(m, 0.5, g)
    before = [int(mk.sum()) for _, mk in m.masked()]
    MV.prune_regrow(m, 0.1, g, by_magnitude=True)
    MV.prune_regrow(m, 0.1, g, by_magnitude=False)
    assert [int(mk.sum()) for _, mk in m.masked()] == before
