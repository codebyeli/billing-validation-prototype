# Billing Validation Prototype

An AI-powered billing validation system that detects discrepancies between timesheets, contracts, and billing records before invoices reach clients.

## What It Does

Compares three data sources to automatically flag:

| Issue | Description |
|---|---|
| `RATE_MISMATCH` | Charged rate differs from contractual rate |
| `OVERBILLING` | Billed hours exceed timesheet hours |
| `CONTRACT_VIOLATION` | Billed hours exceed weekly contract maximum |
| `MISSING_TIMESHEET` | No timesheet record found for employee/project |
| `MISSING_CONTRACT` | No contract on file for the billed project |

Each record is marked **OK** or **ERROR**, with a plain-English AI explanation and corrective actions.

## Project Structure

```
billing-validator/
├── data/
│   ├── timesheet.csv       # Employee hours worked per project
│   ├── contracts.csv       # Contractual rates and max hours
│   └── billing.csv         # Actual billed hours and rates
├── scripts/
│   └── validate.py         # Core validation engine
├── prompts/
│   └── system_prompt.txt   # AI prompt for discrepancy explanations
├── outputs/
│   └── validation_results.csv   # Generated after running validate.py
└── README.md
```