import unittest
from pathlib import Path

class ForkTest(unittest.TestCase):
    def test_matched(self):
        self.assertTrue(Path(__file__).with_name('h2e2_forks.py').exists(), 'missing fork runner')
        import h2e2_forks as f
        self.assertTrue(all(f.controls().values()))
        self.assertEqual(f.select([0, -1, -2]), 0)
        self.assertEqual(f.select([0, 1, 2]), 2)

if __name__ == '__main__':
    unittest.main()
