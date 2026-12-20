
import pandas as pd

from app.data_loader import load_datasets


def get_all_outlets():
    data = load_datasets()
    return data["outlets"].copy()


def get_outlet_by_code(outlet_code):
    outlets = get_all_outlets()

    result = outlets[
        outlets["Outlet Code"].astype(str) == str(outlet_code)
    ]

    if result.empty:
        return None

    return result.iloc[0].to_dict()


def search_outlets(search_text):
    outlets = get_all_outlets()

    if not search_text:
        return outlets

    search_text = str(search_text).strip()

    searchable_columns = [
        "Outlet Code",
        "Outlet Name",
        "Town",
        "Owner Name"
    ]

    mask = pd.Series(False, index=outlets.index)

    for column in searchable_columns:
        mask |= (
            outlets[column]
            .fillna("")
            .astype(str)
            .str.contains(search_text, case=False, na=False)
        )

    return outlets[mask].copy()


def get_outlets_by_town(town):
    outlets = get_all_outlets()

    return outlets[
        outlets["Town"].fillna("").str.lower() == str(town).lower()
    ].copy()


def get_outlet_billing(outlet_code):
    data = load_datasets()
    billing = data["billing"]

    return billing[
        billing["Outlet Code"].astype(str) == str(outlet_code)
    ].sort_values("Month").copy()


def get_outlet_visits(outlet_code):
    data = load_datasets()
    visits = data["visits"]

    return visits[
        visits["Outlet Code"].astype(str) == str(outlet_code)
    ].copy()

