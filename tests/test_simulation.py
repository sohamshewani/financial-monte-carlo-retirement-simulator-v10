import unittest
from simulation import run_simulation
from finance import Asset, initialize_assets

class TestSimulation(unittest.TestCase):
    def test_run_simulation(self):
        assets = initialize_assets()
        results = run_simulation(assets, 10, 30, 65, 50000)
        self.assertEqual(len(results), 10)
        for result in results:
            self.assertIn('Final Cashflow', result)

if __name__ == '__main__':
    unittest.main()