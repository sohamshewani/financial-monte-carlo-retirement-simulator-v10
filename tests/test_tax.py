import unittest
from tax import manage_tax_losses
from finance import Asset

class TestTax(unittest.TestCase):
    def test_manage_tax_losses(self):
        assets = {'Stock': Asset('Stock', 10000, 0.08)}
        cashflow = 100000
        manage_tax_losses(assets, cashflow)
        self.assertEqual(cashflow, 92000)

if __name__ == '__main__':
    unittest.main()