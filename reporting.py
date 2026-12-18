import pandas as pd
from config import SIMULATION_RUNS, STARTING_AGE, RETIREMENT_AGE, TAX_FREE_CASHFLOW

def generate_report(results):
    df = pd.DataFrame(results)
    df.insert(0, 'Simulation Run', range(1, SIMULATION_RUNS + 1))
    df.insert(1, 'Start Age', STARTING_AGE)
    df.insert(2, 'Retirement Age', RETIREMENT_AGE)
    df.insert(3, 'Tax Free Cashflow', TAX_FREE_CASHFLOW)
    df.to_csv('results.csv', index=False)