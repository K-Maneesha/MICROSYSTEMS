
import streamlit as st
import pandas as pd
import plotly.express as px

from app.data_loader import load_datasets


def prepare_data():
    data = load_datasets()

    bdms = data["bdms"].copy()
    outlets = data["outlets"].copy()
    billing = data["billing"].copy()
    visits = data["visits"].copy()

    billing["Units"] = pd.to_numeric(
        billing["Units"], errors="coerce"
    ).fillna(0)

    billing["Value"] = pd.to_numeric(
        billing["Value"], errors="coerce"
    ).fillna(0)

    visits["Duration (mins)"] = pd.to_numeric(
        visits["Duration (mins)"], errors="coerce"
    )

    return bdms, outlets, billing, visits


def show_management_dashboard():

    st.title("Management Dashboard")
    st.caption(
        "Retail performance overview and field operations monitoring"
    )

    bdms, outlets, billing, visits = prepare_data()

    # KPI SECTION
    st.subheader("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total BDMs", f"{len(bdms):,}")
    col2.metric("Total Outlets", f"{len(outlets):,}")
    col3.metric("Historical Visits", f"{len(visits):,}")
    col4.metric("Billing Records", f"{len(billing):,}")

    st.divider()

    # OUTLET ANALYSIS
    st.subheader("Outlet Analysis")

    col1, col2 = st.columns(2)

    with col1:
        outlet_types = (
            outlets["Type"]
            .fillna("Unknown")
            .value_counts()
            .reset_index()
        )

        outlet_types.columns = ["Outlet Type", "Count"]

        fig = px.pie(
            outlet_types,
            names="Outlet Type",
            values="Count",
            hole=0.45,
            title="Outlet Type Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        town_data = (
            outlets["Town"]
            .fillna("Unknown")
            .value_counts()
            .head(10)
            .reset_index()
        )

        town_data.columns = ["Town", "Outlet Count"]

        fig = px.bar(
            town_data,
            x="Town",
            y="Outlet Count",
            title="Top 10 Towns by Outlet Count",
            text="Outlet Count"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # BILLING ANALYSIS
    st.subheader("Billing Performance")

    billing["Month"] = billing["Month"].astype(str)

    monthly_billing = (
        billing.groupby("Month", as_index=False)
        .agg(
            Total_Sales=("Value", "sum"),
            Total_Units=("Units", "sum"),
            Active_Outlets=("Outlet Code", "nunique")
        )
    )

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            monthly_billing,
            x="Month",
            y="Total_Sales",
            title="Monthly Sales Value",
            text_auto=False
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.line(
            monthly_billing,
            x="Month",
            y="Total_Units",
            markers=True,
            title="Monthly Units Sold"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("**Monthly Billing Summary**")

    st.dataframe(
        monthly_billing,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # BDM VISIT ANALYSIS
    st.subheader("BDM Field Performance")

    bdm_visits = (
        visits.groupby(
            ["BDM Code", "BDM Name"],
            as_index=False
        )
        .agg(
            Total_Visits=("Visit ID", "count"),
            Average_Duration=("Duration (mins)", "mean")
        )
    )

    bdm_visits["Average_Duration"] = (
        bdm_visits["Average_Duration"].round(1)
    )

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            bdm_visits,
            x="BDM Name",
            y="Total_Visits",
            title="BDM-wise Historical Visits",
            text="Total_Visits"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.bar(
            bdm_visits,
            x="BDM Name",
            y="Average_Duration",
            title="Average Visit Duration (Minutes)"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("**BDM Performance Summary**")

    st.dataframe(
        bdm_visits,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Note: Historical billing and visit records are displayed "
        "from the supplied CSV datasets."
    )
