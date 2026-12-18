import numpy as np
import pandas as pd

from config import SIMULATION_RUNS, INITIAL_INVESTMENT, STARTING_AGE, RETIREMENT_AGE, INTEREST_RATE, INFLATION_RATE, RETIREE_SAVINGS, TAX_FREE_CASHFLOW

class Asset:
    def __init__(self, name, initial_value, growth_rate):
        self.name = name
        self.initial_value = initial_value
        self.growth_rate = growth_rate

    def value(self, year):
        return self.initial_value * (1 + self.growth_rate) ** year

def initialize_assets():
    assets = {
        'Stock': Asset('Stock', INITIAL_INVESTMENT, 0.08),
        'Bond': Asset('Bond', INITIAL_INVESTMENT, 0.04),
        'Real Estate': Asset('Real Estate', INITIAL_INVESTMENT, 0.06)
    }
    return assets