import pandas as pd
from pathlib import Path

def load_data(data_dir: str = "../data") -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    base = Path(data_dir)
    timesheet = pd.read_csv(base / "timesheet.csv")
    contracts = pd.read_csv(base / "contracts.csv")
    billing = pd.read_csv(base / "billing.csv")
    return timesheet, contracts, billing

def validate(timesheet: pd.DataFrame, contracts: pd.DataFrame, billing: pd.DataFrame) -> pd.DataFrame:
    merged = billing.merge(contracts, on="Project", how="left")
    merged = merged.merge(
        timesheet[["Employee_ID", "Project", "Hours_Worked", "Employee_Name"]],
        on=["Employee_ID", "Project"],
        how="left",
    )

    results = []

    for _, row in merged.iterrows():
        issues = []
        if pd.notna(row["Rate_per_Hour"]) and row["Rate_Charged"] != row["Rate_per_Hour"]:
            issues.append(
                f"RATE_MISMATCH: billed at ${row['Rate_Charged']}/hr but contract says ${row['Rate_per_Hour']}/hr"
            )
        if pd.notna(row["Hours_Worked"]) and row["Hours_Billed"] > row["Hours_Worked"]:
            excess = row["Hours_Billed"] - row["Hours_Worked"]
            issues.append(
                f"OVERBILLING: billed {row['Hours_Billed']}h but timesheet shows {row['Hours_Worked']}h (+{excess}h)"
            )
        if pd.notna(row["Max_Hours_Per_Week"]) and row["Hours_Billed"] > row["Max_Hours_Per_Week"]:
            excess = row["Hours_Billed"] - row["Max_Hours_Per_Week"]
            issues.append(
                f"CONTRACT_VIOLATION: {row['Hours_Billed']}h billed exceeds max {row['Max_Hours_Per_Week']}h/week (+{excess}h)"
            )
        if pd.isna(row.get("Hours_Worked")):
            issues.append("MISSING_TIMESHEET: no timesheet record found for this employee/project")
        if pd.isna(row.get("Rate_per_Hour")):
            issues.append("MISSING_CONTRACT: no contract found for this project")
            
        expected_amount = (
            row["Hours_Worked"] * row["Rate_per_Hour"]
            if pd.notna(row.get("Hours_Worked")) and pd.notna(row.get("Rate_per_Hour"))
            else None
        )
        billed_amount = row["Hours_Billed"] * row["Rate_Charged"]

        results.append(
            {
                "Employee_ID": int(row["Employee_ID"]),
                "Employee_Name": row.get("Employee_Name", "Unknown"),
                "Project": row["Project"],
                "Hours_Worked": row.get("Hours_Worked"),
                "Hours_Billed": row["Hours_Billed"],
                "Hours_Delta": (
                    row["Hours_Billed"] - row["Hours_Worked"]
                    if pd.notna(row.get("Hours_Worked"))
                    else None
                ),
                "Contract_Rate": row.get("Rate_per_Hour"),
                "Charged_Rate": row["Rate_Charged"],
                "Rate_Delta": (
                    row["Rate_Charged"] - row["Rate_per_Hour"]
                    if pd.notna(row.get("Rate_per_Hour"))
                    else None
                ),
                "Max_Hours": row.get("Max_Hours_Per_Week"),
                "Expected_Amount": expected_amount,
                "Billed_Amount": billed_amount,
                "Amount_Delta": (billed_amount - expected_amount if expected_amount is not None else None),
                "Flag": "ERROR" if issues else "OK",
                "Issues": "; ".join(issues) if issues else "None",
            }
        )

    return pd.DataFrame(results)

if __name__ == "__main__":
    timesheet, contracts, billing = load_data()
    results = validate(timesheet, contracts, billing)
    print(results)