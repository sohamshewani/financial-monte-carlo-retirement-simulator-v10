from finance import initialize_assets
from simulation import run_simulation
from reporting import generate_report
from config import SIMULATION_RUNS, STARTING_AGE, RETIREMENT_AGE, TAX_FREE_CASHFLOW

if __name__ == '__main__':
    assets = initialize_assets()
    results = run_simulation(assets, SIMULATION_RUNS, STARTING_AGE, RETIREMENT_AGE, TAX_FREE_CASHFLOW)
    generate_report(results)