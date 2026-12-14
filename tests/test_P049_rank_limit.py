"""Regression tests for the P049 rank-limit block formula."""
import importlib.util
from fractions import Fraction
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "p049_rank_limit", ROOT / "experiments/P049_rank_limit.py"
)
P049 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P049)


class RankLimitTests(unittest.TestCase):
    def test_exact_truncation_all_small_subsets(self):
        self.assertEqual(P049.check_truncation(), 4088)

    def test_exact_block_integrals(self):
        for K, expected in ((2, Fraction(3, 8)),
                            (3, Fraction(23, 36)),
                            (5, Fraction(889, 960)),
                            (7, Fraction(179853, 156800))):
            with self.subTest(K=K):
                self.assertEqual(P049.block_integral(K, Fraction(1, 2)),
                                 expected)


if __name__ == "__main__":
    unittest.main()
