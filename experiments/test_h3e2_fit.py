import unittest
import torch
from experiments import h3e2_fit as fit


class FitTest(unittest.TestCase):
    def test_exposure(self):
        p, b = fit.schedules(221)
        fit.audit_batches(p, b)
        self.assertEqual(tuple(p.shape), (1200, 32))
        self.assertTrue(((b < 48).sum(1) == 16).all())
        self.assertLess((p < 48).sum(), 1500)
        with self.assertRaisesRegex(ValueError, 'budget'):
            fit.audit_batches(p[:-1], b)
        broken = b.clone()
        broken[0, torch.where(b[0] < 48)[0][0]] = 48
        with self.assertRaisesRegex(ValueError, 'allocation'):
            fit.audit_batches(p, broken)

    def test_train_only(self):
        train = fit.training()
        self.assertEqual(train['dom'].tolist(), ['bits']*48 + ['graph']*2416)
        fit.controls(train)

    def test_gate(self):
        self.assertEqual(fit.forecasts([[0, 2416], [48, 1600]]), [True]*3)
        self.assertEqual(fit.forecasts([[48, 2416]]*2), [False]*3)


