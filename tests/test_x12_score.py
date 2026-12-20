"""Regression tests from the ChatGPT audit of 2026-12-19 (findings 2 and 3), on synthetic numbers only."""
import sys, pathlib, importlib.util, numpy as np
s = importlib.util.spec_from_file_location('x12score', pathlib.Path(__file__).resolve().parents[1] / 'experiments/x12/score.py'); S = importlib.util.module_from_spec(s); s.loader.exec_module(S); J = np.array([-.3, .2, .1, -.1, .25, -.15])
def arms(**k): return {a: k.get(a, 60.) + J * (i + 1) / 4 for i, a in enumerate(('true', 'none', 'shuf', 'untrained', 'met', 'conv'))}
GOOD = dict(true=66, met=70)
def test_both_supported(): assert [x.split(':')[0] for x in S.conclude(arms(**GOOD), arms(**GOOD), True)] == ['SUPPORTED', 'SUPPORTED']
def test_audit_case_fails_both(): p, v = S.conclude(arms(true=63, met=60, conv=70), arms(), True); assert p.startswith('UNINFORMATIVE') and v.startswith('REJECTED')
def test_pairing_effect_without_practical_value(): p, v = S.conclude(arms(**GOOD, conv=75), arms(**GOOD), True); assert p == 'SUPPORTED' and v.startswith('REJECTED')
def test_matching_must_improve_too(): assert S.conclude(arms(**GOOD), arms(true=60, met=60), True)[0] == 'UNDECIDED'
def test_pairing_effect_without_beating_untrained(): assert S.conclude(arms(**GOOD, untrained=67), arms(**GOOD), True)[0].startswith('PAIRING EFFECT ONLY')
def test_control_must_beat_untrained_too(): assert S.conclude(arms(**GOOD, untrained=69), arms(**GOOD), True)[0].startswith('UNINFORMATIVE')
def test_shuffled_must_be_beaten(): assert S.conclude(arms(**GOOD, shuf=67), arms(**GOOD), True)[0] == 'UNDECIDED'
def test_small_gain(): assert S.conclude(arms(true=60.5, met=70), arms(**GOOD), True)[0] == 'NO USEFUL GAIN'
def test_leak_blocks_every_claim(): assert all(x.startswith('NO CLAIM') for x in S.conclude(arms(**GOOD), arms(**GOOD), False))
def test_leak_check():
    r = np.random.default_rng(0); n = 576; clean = r.normal(0, 25, n); told = np.where(r.random(n) < .2, 47., r.normal(0, 25, n)); assert S.leak(dict(a=clean, leak_control=told), ('a', 'leak_control'))[0]
    assert not S.leak(dict(a=told, leak_control=told), ('a', 'leak_control'))[0]          # a real leak is caught
    assert not S.leak(dict(a=clean, leak_control=clean), ('a', 'leak_control'))[0]        # a check that cannot see a leak does not count
