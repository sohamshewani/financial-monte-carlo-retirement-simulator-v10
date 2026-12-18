import numpy as np
from finance import Asset
from config import TAX_FREE_CASHFLOW, INTEREST_RATE, INFLATION_RATE, RETIREE_SAVINGS

def manage_tax_losses(assets, cashflow):
    losses = 0
    for asset in assets.values():
        losses += asset.value(0) * (1 + INTEREST_RATE - INFLATION_RATE - RETIREE_SAVINGS) - asset.value(1)
    if losses > 0:
        cashflow -= min(cashflow, losses)
    return cashflow