"""Exact regression check for the P049 endpoint ordering."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "p049_endpoint_bounds", ROOT / "experiments/P049_endpoint_bounds.py"
)
P049 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P049)


class EndpointBoundsTests(unittest.TestCase):
    def test_certified_characteristic_ordering(self):
        P049.verify()


if __name__ == "__main__":
    unittest.main()
