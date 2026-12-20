
import streamlit as st
import pandas as pd
import plotly.express as px

from app.data_loader import load_datasets


def show_billing_management():

    st.title("Billing & Collections")
    st.caption("Monitor retail billing and sales performance.")

    data = load_datasets()

    billing = data["billing"].copy()
    outlets = data["outlets"].copy()

    # --------------------------------------
    # DATA PREPARATION
    # --------------------------------------

    billing["Units"] = pd.to_numeric(
        billing["Units"], errors="coerce"
    ).fillna(0)

    billing["Value"] = pd.to_numeric(
        billing["Value"], errors="coerce"
    ).fillna(0)

    billing["Month"] = billing["Month"].astype(str)

    billing = billing.merge(
        outlets[["Outlet Code", "Outlet Name", "Town", "Type"]],
        on="Outlet Code",
        how="left"
    )

    # --------------------------------------
    # BILLING OVERVIEW
    # --------------------------------------

    st.subheader("Billing Overview")

    total_sales = billing["Value"].sum()
    total_units = billing["Units"].sum()
    billing_outlets = billing["Outlet Code"].nunique()
    billing_records = len(billing)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Billing Value", f"₹{total_sales:,.0f}")
    col2.metric("Total Units Sold", f"{total_units:,.0f}")
    col3.metric("Billed Outlets", f"{billing_outlets:,}")
    col4.metric("Billing Records", f"{billing_records:,}")

    st.divider()

    # --------------------------------------
    # MONTHLY SALES
    # --------------------------------------

    st.subheader("Monthly Sales Performance")

    monthly = (
        billing.groupby("Month", as_index=False)
        .agg(
            Total_Sales=("Value", "sum"),
            Total_Units=("Units", "sum")
        )
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            monthly,
            x="Month",
            y="Total_Sales",
            title="Monthly Billing Value",
            labels={
                "Month": "Month",
                "Total_Sales": "Billing Value (₹)"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.line(
            monthly,
            x="Month",
            y="Total_Units",
            markers=True,
            title="Monthly Units Sold"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # --------------------------------------
    # TOP OUTLETS
    # --------------------------------------

    st.subheader("Top Performing Outlets")

    outlet_summary = (
        billing.groupby(
            ["Outlet Code", "Outlet Name", "Town"],
            as_index=False
        )
        .agg(
            Total_Sales=("Value", "sum"),
            Total_Units=("Units", "sum")
        )
        .sort_values("Total_Sales", ascending=False)
    )

    top_outlets = outlet_summary.head(10)

    fig = px.bar(
        top_outlets.sort_values("Total_Sales"),
        x="Total_Sales",
        y="Outlet Name",
        orientation="h",
        title="Top 10 Outlets by Billing Value"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # --------------------------------------
    # SEARCH AND FILTER
    # --------------------------------------

    st.subheader("Billing Records")

    search_text = st.text_input(
        "Search Outlet",
        placeholder="Enter outlet code, outlet name or town"
    )

    col1, col2 = st.columns(2)

    with col1:

        months = sorted(billing["Month"].dropna().unique())

        selected_month = st.selectbox(
            "Filter by Month",
            ["All Months"] + months
        )

    with col2:

        towns = sorted(
            billing["Town"].dropna().astype(str).unique()
        )

        selected_town = st.selectbox(
            "Filter by Town",
            ["All Towns"] + towns
        )

    filtered = billing.copy()

    if search_text.strip():

        mask = (
            filtered["Outlet Code"].astype(str).str.contains(
                search_text, case=False, na=False
            )
            |
            filtered["Outlet Name"].fillna("").str.contains(
                search_text, case=False, na=False
            )
            |
            filtered["Town"].fillna("").str.contains(
                search_text, case=False, na=False
            )
        )

        filtered = filtered[mask]

    if selected_month != "All Months":

        filtered = filtered[
            filtered["Month"] == selected_month
        ]

    if selected_town != "All Towns":

        filtered = filtered[
            filtered["Town"] == selected_town
        ]

    st.caption(f"Showing {len(filtered):,} billing records")

    display_columns = [
        "Outlet Code",
        "Outlet Name",
        "Town",
        "Type",
        "Month",
        "Units",
        "Value"
    ]

    st.dataframe(
        filtered[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Billing information is sourced from billing-monthly.csv. "
        "The dataset contains historical billing values, not verified "
        "payment collection transactions."
    )
