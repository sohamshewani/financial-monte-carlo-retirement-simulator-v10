import unittest
from reporting import generate_report
import pandas as pd

class TestReporting(unittest.TestCase):
    def test_generate_report(self):
        results = [{'Final Cashflow': 500000}, {'Final Cashflow': 550000}]
        generate_report(results)
        df = pd.read_csv('results.csv')
        self.assertEqual(df.shape, (2, 5))
        self.assertEqual(df.iloc[0]['Start Age'], 30)
        self.assertEqual(df.iloc[1]['Retirement Age'], 65)

if __name__ == '__main__':
    unittest.main()