import pandas as pd
from pathlib import Path

def load_data(data_dir: str = "../data") -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    base = Path(data_dir)
    timesheet = pd.read_csv(base / "timesheet.csv")
    contracts = pd.read_csv(base / "contracts.csv")
    billing = pd.read_csv(base / "billing.csv")
    return timesheet, contracts, billing

if __name__ == "__main__":
    timesheet, contracts, billing = load_data()
    print("Data loaded successfully.")
