import unittest
from finance import Asset, initialize_assets

class TestFinance(unittest.TestCase):
    def test_asset_value(self):
        asset = Asset('Stock', 10000, 0.08)
        self.assertEqual(asset.value(1), 10800)
        self.assertEqual(asset.value(2), 11664)

    def test_initialize_assets(self):
        assets = initialize_assets()
        self.assertEqual(len(assets), 3)
        self.assertIn('Stock', assets)
        self.assertIn('Bond', assets)
        self.assertIn('Real Estate', assets)

if __name__ == '__main__':
    unittest.main()