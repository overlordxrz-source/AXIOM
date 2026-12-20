"""X12 scorer: cases from the ChatGPT audit (2026-12-19) and from the pre-registration review, on synthetic numbers only."""
import pathlib, importlib.util, json, numpy as np, pytest
s = importlib.util.spec_from_file_location('x12score', pathlib.Path(__file__).resolve().parents[1] / 'experiments/x12/score.py'); S = importlib.util.module_from_spec(s); s.loader.exec_module(S); J = np.array([-.3, .2, .1, -.2, .3, -.1])
def arms(**k): k.setdefault('true_best', k.get('true', 60.)); return {a: k.get(a, 60.) + J * (i + 1) / 4 for i, a in enumerate(('true', 'none', 'shuf', 'same', 'untrained', 'met', 'conv', 'true_best'))}
GOOD = dict(true=66, met=70); first = lambda *a, **k: S.conclude(*a, **k)[0]
def test_both_supported(): assert [x.split(':')[0] for x in S.conclude(arms(**GOOD), arms(**GOOD), True)] == ['SUPPORTED', 'SUPPORTED']
def test_audit_case_fails_both(): p, v = S.conclude(arms(true=63, met=60, conv=70), arms(), True); assert p.startswith('UNINFORMATIVE') and v.startswith('REJECTED')
def test_pairing_effect_without_practical_value(): p, v = S.conclude(arms(**GOOD, conv=75), arms(**GOOD), True); assert p == 'SUPPORTED' and v.startswith('REJECTED')
def test_matching_must_improve_too(): assert first(arms(**GOOD), arms(true=60, met=60), True) == 'UNDECIDED'
def test_not_beating_untrained(): assert 'untrained' in first(arms(**GOOD, untrained=67), arms(**GOOD), True)
def test_not_beating_same_surface_matching(): p = first(arms(**GOOD, same=66.5), arms(**GOOD), True); assert p.startswith('GAIN, NOT THE FULL CLAIM') and 'same surface' in p
def test_one_family_cannot_carry_the_claim(): assert 'beyond these' in first(arms(**GOOD), arms(**GOOD), True, -1.8)
def test_control_must_beat_untrained_too(): assert first(arms(**GOOD, untrained=69), arms(**GOOD), True).startswith('UNINFORMATIVE')
def test_control_needs_its_interval(): a = arms(**GOOD); a['met'] = a['none'] + np.array([20, -8, 1, 0, 2, 1.]); assert first(a, arms(**GOOD), True).startswith('UNINFORMATIVE')
def test_uninformative_comes_before_supported(): assert first(arms(true=66, met=61), arms(**GOOD), True).startswith('UNINFORMATIVE')
def test_shuffled_must_be_beaten(): assert first(arms(**GOOD, shuf=67), arms(**GOOD), True) == 'UNDECIDED'
def test_small_gain(): assert first(arms(true=60.5, met=70), arms(**GOOD), True) == 'NO USEFUL GAIN'
def test_negative_verdicts_need_both_readings(): p, v = S.conclude(arms(true=60.5, true_best=65, met=70, conv=64), arms(**GOOD), True); assert p == 'UNDECIDED' and v == 'NOT SHOWN'
def test_leak_blocks_every_claim(): assert all(x.startswith('NO CLAIM') for x in S.conclude(arms(**GOOD), arms(**GOOD), False))
def test_leak_check():
    r = np.random.default_rng(0); n = 576; clean = r.normal(0, 22, n); told = np.where(r.random(n) < .2, 22., 0) + r.normal(0, 22, n); assert S.leak(dict(a=clean, leak_control=told), ('a', 'leak_control'))[0]
    assert not S.leak(dict(a=told, leak_control=told), ('a', 'leak_control'))[0]          # a real leak is caught
    assert not S.leak(dict(a=clean, leak_control=clean), ('a', 'leak_control'))[0]        # a check that cannot see a leak does not count
def files(d, drop=(), **t):
    for s_ in range(6):
        for w in ('eval', 'sym'):
            if (w, s_) not in drop: json.dump(dict(seed=s_, what=w, ninst=8, env={}, rec=[dict(group='blind', family=f'f{i}', inst=j, acc={'a|0': 1.}, match={'a': 1.}, centre={'a': 1.}) for i in range(12) for j in range(8) if (w, s_, i) not in drop] + [dict(group='trained', family=f't{i}', inst=j, acc={'a|0': 1.}, match={'a': 1.}, centre={'a': 1.}) for i in range(16) for j in range(2) if w == 'eval' and (w, s_, 'trained') not in drop]), open(d / f'{w}_{s_}.json', 'w'))
        for m in ('true', 'none', 'shuf', 'same', 'told', 'met', 'symtrue'): json.dump(dict(dict(seed=s_, mode=m, steps=16000, setting=S.SETTING, env={}, kinds=28 if m == 'met' else 16), **t), open(d / f'train_{s_}_{m}.json', 'w'))
def test_complete_set_is_accepted(tmp_path): files(tmp_path); assert len(S.load(list(range(6)), tmp_path)) == 12
@pytest.mark.parametrize('seeds', ([0, 2, 4], [0, 0, 0, 1, 1, 1], [1, 2, 3, 4, 5, 6]))
def test_wrong_seeds_refused(tmp_path, seeds):
    files(tmp_path)
    with pytest.raises(AssertionError): S.load(seeds, tmp_path)
@pytest.mark.parametrize('drop', ([('sym', 3)], [('eval', 2)], [('eval', 2, 5)], [('eval', 4, 'trained')], [('sym', 0, 11)]))
def test_missing_data_refused(tmp_path, drop):
    files(tmp_path, drop)
    with pytest.raises((AssertionError, FileNotFoundError)): S.load(list(range(6)), tmp_path)
@pytest.mark.parametrize('t', (dict(steps=4000), dict(setting=dict(pw=.3, G=12, m=48)), dict(env=dict(X12_FAKE='1')), dict(kinds=17)))
def test_unregistered_training_refused(tmp_path, t):
    files(tmp_path, **t)
    with pytest.raises(AssertionError): S.load(list(range(6)), tmp_path)
