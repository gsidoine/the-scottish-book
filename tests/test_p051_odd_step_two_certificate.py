"""Replay the unbounded P051 odd-period step-two certificate."""
import subprocess
import sys
import unittest
from pathlib import Path


class OddStepTwoCertificateTests(unittest.TestCase):
    def test_exact_arithmetic_and_propositional_certificate(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run(
            [sys.executable, str(root / "experiments/P051_odd_step_two_certificate.py")],
            cwd=root, capture_output=True, text=True, check=True, timeout=60,
        )
        self.assertIn("p parity=0: 344 exact arithmetic lemmas", result.stdout)
        self.assertIn("p parity=1: 378 exact arithmetic lemmas", result.stdout)
        self.assertEqual(result.stdout.count("UNSAT"), 2)


if __name__ == "__main__":
    unittest.main()
