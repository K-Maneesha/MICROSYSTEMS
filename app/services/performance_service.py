
import pandas as pd

from app.data_loader import load_datasets


def get_monthly_billing():
    data = load_datasets()
    billing = data["billing"].copy()

    monthly_summary = (
        billing.groupby("Month", as_index=False)
        .agg(
            total_units=("Units", "sum"),
            total_sales=("Value", "sum"),
            active_outlets=("Outlet Code", "nunique")
        )
        .sort_values("Month")
    )

    return monthly_summary


def get_outlet_performance(outlet_code):
    data = load_datasets()
    billing = data["billing"]

    outlet_data = billing[
        billing["Outlet Code"].astype(str) == str(outlet_code)
    ].copy()

    if outlet_data.empty:
        return pd.DataFrame(
            columns=["Month", "Units", "Value"]
        )

    return outlet_data.sort_values("Month")


def get_bdm_visit_performance(bdm_code):
    data = load_datasets()
    visits = data["visits"]

    bdm_visits = visits[
        visits["BDM Code"].astype(str) == str(bdm_code)
    ].copy()

    if bdm_visits.empty:
        return {
            "total_visits": 0,
            "completed_visits": 0,
            "total_duration": 0,
            "average_duration": 0
        }

    duration = pd.to_numeric(
        bdm_visits["Duration (mins)"],
        errors="coerce"
    )

    valid_duration = duration.dropna()

    return {
        "total_visits": len(bdm_visits),
        "completed_visits": int(
            valid_duration.gt(0).sum()
        ),
        "total_duration": int(valid_duration.sum()),
        "average_duration": round(
            valid_duration.mean(), 2
        ) if not valid_duration.empty else 0
    }


def get_outlet_billing_comparison(outlet_code):
    billing = get_outlet_performance(outlet_code)

    if billing.empty:
        return {
            "current_month": None,
            "previous_month": None,
            "change_percentage": None
        }

    billing["Month"] = pd.to_datetime(
        billing["Month"], errors="coerce"
    )

    billing = billing.dropna(subset=["Month"])
    billing = billing.sort_values("Month")

    if len(billing) < 2:
        return {
            "current_month": None,
            "previous_month": None,
            "change_percentage": None
        }

    current_value = float(billing.iloc[-1]["Value"])
    previous_value = float(billing.iloc[-2]["Value"])

    if previous_value == 0:
        change = None
    else:
        change = round(
            ((current_value - previous_value) / previous_value) * 100,
            2
        )

    return {
        "current_month": current_value,
        "previous_month": previous_value,
        "change_percentage": change
    }
