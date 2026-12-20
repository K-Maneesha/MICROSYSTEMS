
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_datasets():
    files = {
        "bdms": "bdms.csv",
        "outlets": "outlets.csv",
        "billing": "billing-monthly.csv",
        "visits": "visit-log.csv"
    }

    data = {}

    for name, filename in files.items():
        file_path = DATA_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(f"Missing file: {file_path}")

        data[name] = pd.read_csv(file_path)

    return data


def validate_datasets(data):
    report = {}

    for name, df in data.items():
        report[name] = {
            "rows": len(df),
            "columns": len(df.columns),
            "missing_values": df.isnull().sum().to_dict(),
            "duplicate_rows": int(df.duplicated().sum())
        }

    unique_keys = {
        "bdms": ["BDM Code"],
        "outlets": ["Outlet Code"],
        "billing": ["Outlet Code", "Month"],
        "visits": ["Visit ID"]
    }

    for name, columns in unique_keys.items():
        df = data[name]
        report[name]["duplicate_keys"] = int(
            df.duplicated(subset=columns).sum()
        )

    # Check references between datasets
    outlet_codes = set(data["outlets"]["Outlet Code"].dropna())
    bdm_codes = set(data["bdms"]["BDM Code"].dropna())

    billing_outlet_errors = (
        ~data["billing"]["Outlet Code"].isin(outlet_codes)
    ).sum()

    visit_outlet_errors = (
        ~data["visits"]["Outlet Code"].isin(outlet_codes)
    ).sum()

    visit_bdm_errors = (
        ~data["visits"]["BDM Code"].isin(bdm_codes)
    ).sum()

    report["reference_checks"] = {
        "billing_outlet_errors": int(billing_outlet_errors),
        "visit_outlet_errors": int(visit_outlet_errors),
        "visit_bdm_errors": int(visit_bdm_errors)
    }

    return report
