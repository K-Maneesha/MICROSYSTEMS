
import streamlit as st
import pandas as pd

from app.data_loader import load_datasets


def show_outlet_management():

    st.title("Outlet Management")
    st.caption("View and analyse retail outlet information.")

    data = load_datasets()
    outlets = data["outlets"].copy()

    billing = data["billing"].copy()
    visits = data["visits"].copy()

    # --------------------------------------
    # DATA PREPARATION
    # --------------------------------------

    billing_summary = (
        billing.groupby("Outlet Code", as_index=False)
        .agg(
            Total_Sales=("Value", "sum"),
            Total_Units=("Units", "sum")
        )
    )

    visit_summary = (
        visits.groupby("Outlet Code")
        .size()
        .reset_index(name="Historical Visits")
    )

    outlets = outlets.merge(
        billing_summary,
        on="Outlet Code",
        how="left"
    )

    outlets = outlets.merge(
        visit_summary,
        on="Outlet Code",
        how="left"
    )

    outlets["Total_Sales"] = outlets["Total_Sales"].fillna(0)
    outlets["Total_Units"] = outlets["Total_Units"].fillna(0)
    outlets["Historical Visits"] = (
        outlets["Historical Visits"].fillna(0).astype(int)
    )

    # --------------------------------------
    # SUMMARY
    # --------------------------------------

    st.subheader("Outlet Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Outlets", f"{len(outlets):,}")

    col2.metric(
        "Outlets with Billing",
        f"{(outlets['Total_Sales'] > 0).sum():,}"
    )

    col3.metric(
        "Outlets without Billing",
        f"{(outlets['Total_Sales'] == 0).sum():,}"
    )

    st.divider()

    # --------------------------------------
    # SEARCH AND FILTER
    # --------------------------------------

    st.subheader("Search & Filter Outlets")

    search_text = st.text_input(
        "Search Outlet",
        placeholder="Enter outlet code, name, town or owner"
    )

    col1, col2 = st.columns(2)

    with col1:

        town_options = sorted(
            outlets["Town"].dropna().astype(str).unique().tolist()
        )

        selected_town = st.selectbox(
            "Filter by Town",
            ["All Towns"] + town_options
        )

    with col2:

        type_options = sorted(
            outlets["Type"].dropna().astype(str).unique().tolist()
        )

        selected_type = st.selectbox(
            "Filter by Outlet Type",
            ["All Types"] + type_options
        )

    filtered = outlets.copy()

    if search_text.strip():

        search_columns = [
            "Outlet Code",
            "Outlet Name",
            "Town",
            "Owner Name"
        ]

        mask = pd.Series(False, index=filtered.index)

        for column in search_columns:

            mask |= (
                filtered[column]
                .fillna("")
                .astype(str)
                .str.contains(
                    search_text.strip(),
                    case=False,
                    na=False
                )
            )

        filtered = filtered[mask]

    if selected_town != "All Towns":

        filtered = filtered[
            filtered["Town"].astype(str) == selected_town
        ]

    if selected_type != "All Types":

        filtered = filtered[
            filtered["Type"].astype(str) == selected_type
        ]

    # --------------------------------------
    # OUTLET DIRECTORY
    # --------------------------------------

    st.divider()

    st.subheader("Outlet Directory")

    st.caption(f"Showing {len(filtered):,} matching outlets")

    display_columns = [
        "Outlet Code",
        "Outlet Name",
        "Type",
        "Town",
        "Owner Name",
        "Phone",
        "Status",
        "Total_Sales",
        "Historical Visits"
    ]

    if filtered.empty:

        st.info("No outlets found for the selected filters.")

    else:

        display_data = filtered[display_columns].rename(
            columns={
                "Total_Sales": "Total Billing Value"
            }
        )

        st.dataframe(
            display_data,
            use_container_width=True,
            hide_index=True
        )

    # --------------------------------------
    # DATA NOTE
    # --------------------------------------

    st.caption(
        "Outlet information is sourced from outlets.csv. "
        "Billing and historical visit summaries are calculated "
        "from the supplied datasets. No BDM ownership is inferred."
    )
