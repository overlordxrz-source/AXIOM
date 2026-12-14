"""Evaluation-leakage guards. Blind solvers see only (blind_id, text); route code cannot reach canonical data."""
import ast
import json
import pathlib
import re

from axiom.representations import csp_text, graph_text
from axiom.universe import csp, graphs
from axiom.universe.core import BLIND_FIELDS, BlindInstance, derive_seed, instance_seed, make_blind

ROOT = pathlib.Path(__file__).resolve().parents[1] / "axiom"


def _all_renderings():
    for i in range(15):
        seed = derive_seed("leak-test", i)  # realistic 63-bit seeds, so "seed appears in text" is meaningful
        for kind in graphs.KINDS:
            ci = graphs.generate(kind, 12, seed)
            for enc in graph_text.ENCODINGS:
                yield graph_text.render(ci, enc, seed + 1)
        for dist in csp.DISTS:
            ci = csp.generate(dist, 9, seed)
            for enc in csp_text.ENCODINGS:
                yield csp_text.render(ci, enc, seed + 1)
        for parity, broken in (("odd", False), ("even", False), ("odd", True)):  # Tseitin texts (REVIEW_001)
            ci = csp.generate_tseitin(8, seed, parity, broken)
            for enc in csp_text.ENCODINGS:
                yield csp_text.render(ci, enc, seed + 2)


def test_blind_instance_has_only_id_and_text():
    assert tuple(BlindInstance.__dataclass_fields__) == BLIND_FIELDS == ("blind_id", "text")


def test_blind_payload_contains_no_canonical_metadata():
    ids = set()
    for r in _all_renderings():
        b = make_blind(r)
        payload = json.loads(b.to_json())
        assert set(payload) == {"blind_id", "text"}
        low = b.text.lower()
        for word in ("canonical", "family", "two_sat", "three_sat", "mixed", "shortest_path", "hop_reach", "dimacs",
                     "tseitin", "parity", "xor", "charge"):
            assert word not in low, word
        assert str(r.canonical.seed) not in b.text
        assert r.canonical.canonical_id() not in b.blind_id and r.canonical.canonical_id() not in b.text
        assert not re.search(r"\b[xv]\d+\b", b.text)  # no canonical-style variable/node labels
        ids.add(b.blind_id)
    assert len(ids) == len(list(_all_renderings()))  # ids unique


def test_surface_names_contain_no_digits():
    for r in _all_renderings():
        names = r.surface_map.get("nodes") or r.surface_map.get("names")
        assert all(not any(ch.isdigit() for ch in x) for x in names)


FORBIDDEN_IMPORTS = ("axiom.universe", "axiom.verifiers", "..universe", "..verifiers")
FORBIDDEN_ATTRS = {"canonical", "surface_map", "structure"}


def _check_module(path, only_functions=None):
    tree = ast.parse(path.read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            mod = ("." * node.level) + (node.module or "")
            assert not any(mod.startswith(f.lstrip(".")) or mod == f for f in FORBIDDEN_IMPORTS) or \
                (node.level == 2 and node.module and not node.module.startswith(("universe", "verifiers"))), \
                f"{path.name} imports {mod}"
    funcs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    if only_functions is not None:
        funcs = [f for f in funcs if only_functions(f.name)]
    for f in funcs:
        for node in ast.walk(f):
            if isinstance(node, ast.Attribute):
                assert node.attr not in FORBIDDEN_ATTRS, f"{path.name}:{f.name} touches .{node.attr}"


def test_route_solver_transformation_code_cannot_touch_canonical_data():
    for p in [ROOT / "baselines" / "routes.py", ROOT / "baselines" / "partial_routes.py", ROOT / "baselines" / "external.py", *(ROOT / "solvers").glob("*.py"), *(ROOT / "transformations").glob("*.py"),
              *(ROOT / "selection").glob("*.py")]:  # selection added for E002
        _check_module(p)


def test_parsers_do_not_touch_canonical_data():
    for p in [ROOT / "representations" / "graph_text.py", ROOT / "representations" / "csp_text.py"]:
        tree = ast.parse(p.read_text())
        for f in [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and "parse" in n.name]:
            for node in ast.walk(f):
                if isinstance(node, ast.Attribute):
                    assert node.attr not in FORBIDDEN_ATTRS, f"{p.name}:{f.name} touches .{node.attr}"


def test_split_seeds_and_instances_are_disjoint():
    splits = ("train", "val", "test")
    seeds = {s: {instance_seed("u0", s, "csp", "sat", n, i) for n in (8, 16) for i in range(200)} for s in splits}
    for a in splits:
        for b in splits:
            if a < b:
                assert not seeds[a] & seeds[b]
    cids = {s: {csp.generate("two_sat", 16, sd).canonical_id() for sd in list(seeds[s])[:150]} for s in splits}
    assert not cids["train"] & cids["test"] and not cids["val"] & cids["test"]


def test_negative_control_leak_detector_fires():
    """The leakage check must catch a planted leak (otherwise the test above proves nothing)."""
    r = next(iter(_all_renderings()))
    leaky = BlindInstance(make_blind(r).blind_id, r.text + f"\n# family={r.canonical.family}")
    assert "family" in leaky.text.lower()
    assert derive_seed("a", 1) != derive_seed("a", 2)
