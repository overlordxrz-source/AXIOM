"""PROPOSE2, the gate, once: S (rule 3 of the second hunt) and T (learner without the leak, gain weight 1, free order) on the check worlds 1000-1119. For the reading only: rule 1 (plainly simple), the earlier S, random order, and S in hindsight without its useless terms."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rules'))
from noleak import *; from simple3 import FOUND3
R1, _, R3 = FOUND3; G = 6758.; FILE = os.path.join(OUT2, 'check.npy')          # the constant printed in noleak.log
NAMES_ = ['S: ' + R3, 'T: the learner', 'rule 1: ' + R1, 'the earlier S', 'random within size, one naming', 'S without its useless terms (hindsight)']
def one_c(s): w = Mended(s); b, _, h = hindsight(w, FOUND3[R3]); return [b, bill_m(w, policy3(load2(), 1., None, G)), bill_m(w, FOUND3[R1]), bill_m(w, RM['queue, success x deepest parts']), bill_m(w, RM['random within size, one naming']), h]
if __name__ == '__main__':
    assert not os.path.exists(FILE), 'the check worlds were used already'; t0 = time.time()
    with Pool(6) as P: B = np.array(P.map(one_c, SETS['check'], 2), float)
    np.save(FILE, B); assert np.isfinite(B).all(); r = np.random.default_rng(0).integers(0, len(B), (10000, len(B)))
    def ratio(a, b): d = B[r, a].sum(1) / B[r, b].sum(1); return f'{B[:, a].sum() / B[:, b].sum():.3f} [{np.quantile(d, .025):.3f}, {np.quantile(d, .975):.3f}], typical {np.exp(np.log(B[:, a] / B[:, b]).mean()):.3f}, cheaper in {(B[:, a] < B[:, b]).sum()} of {len(B)}', B[:, a].sum() / B[:, b].sum(), np.quantile(d, .975)
    for i, n in enumerate(NAMES_): print(f'{n:<62} summed {B[:, i].sum():9.0f}; of S {ratio(i, 0)[0]}')
    t, v, u = ratio(1, 0); print('T of rule 1:', ratio(1, 2)[0]); print('T of the earlier S:', ratio(1, 3)[0]); print(f'GATE T/S = {t}: ' + ('PASSED' if v <= .85 and u < .95 else 'NOT PASSED')); print(f'{time.time() - t0:.0f} s')
