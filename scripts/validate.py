import pandas as pd
from pathlib import Path

def load_data(data_dir: str = "../data") -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    base = Path(data_dir)
    timesheet = pd.read_csv(base / "timesheet.csv")
    contracts = pd.read_csv(base / "contracts.csv")
    billing = pd.read_csv(base / "billing.csv")
    return timesheet, contracts, billing

def validate(contracts: pd.DataFrame, billing: pd.DataFrame) -> pd.DataFrame:
    merged = billing.merge(contracts, on="Project", how="left")
    results = []

    for _, row in merged.iterrows():
        issues = []
        if row["Rate_Charged"] != row["Rate_per_Hour"]:
            issues.append(f"RATE_MISMATCH: billed at ${row['Rate_Charged']}/hr but contract says ${row['Rate_per_Hour']}/hr")
        
        expected_amount = row["Hours_Billed"] * row["Rate_per_Hour"]
        billed_amount = row["Hours_Billed"] * row["Rate_Charged"]

        results.append({
            "Employee_ID": int(row["Employee_ID"]),
            "Project": row["Project"],
            "Hours_Billed": row["Hours_Billed"],
            "Contract_Rate": row["Rate_per_Hour"],
            "Charged_Rate": row["Rate_Charged"],
            "Expected_Amount": expected_amount,
            "Billed_Amount": billed_amount,
            "Flag": "ERROR" if issues else "OK",
            "Issues": "; ".join(issues) if issues else "None",
        })

    return pd.DataFrame(results)

if __name__ == "__main__":
    timesheet, contracts, billing = load_data()
    results = validate(contracts, billing)
    print(results)
