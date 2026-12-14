"""E002 selector components: the tree fits what it should, features are invariant to presentation order,
and feature extraction is charged."""
import random

from axiom.costs import Ledger
from axiom.representations import csp_text, graph_text
from axiom.selection.features import CSP_GENERIC, CSP_GROUP, GRAPH, csp_features, graph_features
from axiom.selection.tree import RegressionTree
from axiom.universe import csp, graphs
from axiom.universe.core import make_blind


def test_tree_recovers_a_step_and_charges_prediction():
    rng = random.Random(1)
    X = [[rng.random(), rng.random()] for _ in range(200)]
    y = [5.0 if x[1] > 0.6 else 1.0 for x in X]
    t = RegressionTree(max_depth=2, min_leaf=8).fit(X, y)
    assert t.root[0] == "split" and t.root[1] == 1 and abs(t.root[2] - 0.6) < 0.05
    led = Ledger()
    assert abs(t.predict_one([0.1, 0.9], led) - 5.0) < 1e-9 and led.total_ops() >= 2
    assert t.train_ops > 0


def test_tree_constant_target_is_a_leaf():
    t = RegressionTree().fit([[i] for i in range(50)], [2.0] * 50)
    assert t.root == ("leaf", 2.0)


def _parsed(ci, enc, seed):
    r = csp_text.render(ci, enc, seed)
    return csp_text.detect_and_parse(make_blind(r).text, Ledger())[1]


def test_csp_features_invariant_to_rendering_order_and_names():
    ci = csp.generate_tseitin(10, 7, "odd")
    a = csp_features(_parsed(ci, "logic", 1), Ledger())
    b = csp_features(_parsed(ci, "logic", 2), Ledger())  # different names and clause order, same polarity
    assert a == b and len(a) == len(CSP_GENERIC) + len(CSP_GROUP)


def test_group_features_see_xor_groups_and_cost_ops():
    led = Ledger()
    f = csp_features(_parsed(csp.generate_tseitin(10, 7, "odd"), "seating", 3), led)
    g = dict(zip(CSP_GENERIC + CSP_GROUP, f))
    assert g["max_group"] == 4 and abs(g["groups_per_clause"] - 0.25) < 1e-9 and g["w3"] == 1.0
    assert led.total_ops() > 0
    r3 = dict(zip(CSP_GENERIC + CSP_GROUP, csp_features(_parsed(csp.generate("three_sat", 15, 5, alpha=8 / 3), "logic", 1), Ledger())))
    assert r3["max_group"] < 4  # random 3-SAT at this size has no 4-clause groups on one triple (seed-specific)


def test_graph_features_kind_onehot():
    for kind in graphs.KINDS:
        ci = graphs.generate(kind, 20, 3)
        r = graph_text.render(ci, "roads", 4)
        sg = graph_text.detect_and_parse(make_blind(r).text, Ledger())[1]
        f = dict(zip(GRAPH, graph_features(sg, Ledger())))
        assert f["k_shortest"] + f["k_widest"] + f["k_hops"] == 1.0
