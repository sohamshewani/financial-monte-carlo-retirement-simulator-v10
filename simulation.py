import numpy as np
from finance import Asset
from config import SIMULATION_RUNS, STARTING_AGE, RETIREMENT_AGE, INTEREST_RATE, INFLATION_RATE, RETIREE_SAVINGS, TAX_FREE_CASHFLOW

def run_simulation(assets, runs, start_age, retirement_age, tax_free_cashflow):
    results = []
    for _ in range(runs):
        current_age = start_age
        current_assets = {asset.name: asset.initial_value for asset in assets.values()}
        cashflow = 0
        while current_age < retirement_age:
            if current_age > retirement_age - 5:
                cashflow += tax_free_cashflow
            for asset in assets.values():
                current_assets[asset.name] += asset.value(current_age) * (1 + INTEREST_RATE - INFLATION_RATE - RETIREE_SAVINGS)
            current_age += 1
            cashflow -= min(cashflow, current_assets['Stock'] + current_assets['Bond'] + current_assets['Real Estate'])
        results.append({'Final Cashflow': cashflow})
    return results