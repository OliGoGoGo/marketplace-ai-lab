"""All examples are invented counts, not dataset-derived fixtures."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location(
    "lab00_supply_demand", Path(__file__).resolve().parents[1] / "src/supply_demand.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class SyntheticSupplyDemandTests(unittest.TestCase):
    def test_count_ratio_and_no_supply(self):
        self.assertEqual(module.demand_per_available_courier(6, 3), 2)
        self.assertEqual(module.demand_per_available_courier(0, 3), 0)
        self.assertIsNone(module.demand_per_available_courier(6, 0))

    def test_invalid_counts(self):
        for value in (-1, True, 1.5, "3", None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                module.demand_per_available_courier(value, 3)
            with self.subTest(value=value), self.assertRaises(ValueError):
                module.demand_per_available_courier(3, value)
