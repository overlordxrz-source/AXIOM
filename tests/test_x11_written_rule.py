"""Regression tests from the ChatGPT audit of 2026-12-19: the stamped X11 protocol overrides the frozen scorer when the positive control fails."""
import sys, pathlib, numpy as np, pytest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'experiments/x11')); from score_written_rule import verdict
Z = np.array([-.1, .1, -.05, .05, -.02, .02])
@pytest.mark.parametrize('gain,met,want', [(0, 1, 'UNINFORMATIVE'), (3, 1, 'UNINFORMATIVE'), (3, 1.999, 'UNINFORMATIVE'), (3, 2, 'RISING'), (0, 3, 'FLAT'), (-3, 3, 'FLAT'), (.9, 3, 'FLAT'), (1., 3, 'RISING'), (.98, 3, 'UNDECIDED')])
def test_written_rule(gain, met, want): assert verdict(gain + Z, np.full(6, float(met)))[0] == want
def test_noisy_is_undecided(): assert verdict(1 + 40 * Z, np.full(6, 5.))[0] == 'UNDECIDED'
