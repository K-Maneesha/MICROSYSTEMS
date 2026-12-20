
import streamlit as st
import pandas as pd
import plotly.express as px

from app.data_loader import load_datasets
from app.services.outlet_service import get_outlet_billing


def show_my_outlets(user):

    st.title("My Outlets")
    st.caption("Outlets associated with your historical field visits.")

    st.divider()

    bdm_code = user.get("bdm_code")

    if not bdm_code:
        st.warning(
            "Your BDM account is not linked to a BDM code. "
            "Please contact the administrator."
        )
        return

    data = load_datasets()

    all_outlets = data["outlets"].copy()
    all_visits = data["visits"].copy()

    # --------------------------------------
    # FILTER VISITS FOR LOGGED-IN BDM
    # --------------------------------------

    bdm_visits = all_visits[
        all_visits["BDM Code"].astype(str) == str(bdm_code)
    ].copy()

    if bdm_visits.empty:
        st.info(
            "No historical outlet visits are available "
            "for your BDM account."
        )
        return

    # --------------------------------------
    # GET OUTLETS FROM HISTORICAL VISITS
    # --------------------------------------

    visited_codes = (
        bdm_visits["Outlet Code"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    outlets = all_outlets[
        all_outlets["Outlet Code"].astype(str).isin(visited_codes)
    ].copy()

    # --------------------------------------
    # SEARCH
    # --------------------------------------

    search_text = st.text_input(
        "Search Outlets",
        placeholder="Search by outlet name, code, town or owner"
    )

    if search_text.strip():

        search_columns = [
            "Outlet Code",
            "Outlet Name",
            "Town",
            "Owner Name"
        ]

        mask = pd.Series(False, index=outlets.index)

        for column in search_columns:
            mask |= (
                outlets[column]
                .fillna("")
                .astype(str)
                .str.contains(
                    search_text.strip(),
                    case=False,
                    na=False
                )
            )

        outlets = outlets[mask].copy()

    st.metric("Matching Previously Visited Outlets", len(outlets))

    if outlets.empty:
        st.warning("No matching outlets found.")
        return

    st.caption(
        "This list is based on historical visit records. "
        "It does not represent verified outlet ownership."
    )

    # --------------------------------------
    # OUTLET DIRECTORY
    # --------------------------------------

    display_columns = [
        "Outlet Code",
        "Outlet Name",
        "Type",
        "Town",
        "Owner Name",
        "Phone",
        "Status"
    ]

    st.dataframe(
        outlets[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # --------------------------------------
    # SELECT OUTLET
    # --------------------------------------

    st.subheader("Outlet Profile")

    outlet_options = outlets["Outlet Code"].astype(str).tolist()

    outlet_name_map = dict(
        zip(
            outlets["Outlet Code"].astype(str),
            outlets["Outlet Name"].fillna("Unknown")
        )
    )

    selected_code = st.selectbox(
        "Select an Outlet",
        outlet_options,
        format_func=lambda code: (
            f"{code} - {outlet_name_map.get(code, 'Unknown')}"
        )
    )

    selected_outlet = outlets[
        outlets["Outlet Code"].astype(str) == str(selected_code)
    ].iloc[0]

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Outlet Information")

        st.write("**Outlet Code:**", selected_outlet["Outlet Code"])
        st.write("**Outlet Name:**", selected_outlet["Outlet Name"])
        st.write("**Outlet Type:**", selected_outlet["Type"])
        st.write("**Town:**", selected_outlet["Town"])

    with col2:

        st.markdown("#### Contact Information")

        st.write("**Owner:**", selected_outlet["Owner Name"])
        st.write("**Phone:**", selected_outlet["Phone"])
        st.write("**Status:**", selected_outlet["Status"])
        st.write("**Credit Days:**", selected_outlet["Credit Days"])

    st.divider()

    # --------------------------------------
    # BILLING PERFORMANCE
    # --------------------------------------

    st.subheader("Billing Performance")

    billing = get_outlet_billing(selected_code).copy()

    if not billing.empty:

        billing["Value"] = pd.to_numeric(
            billing["Value"], errors="coerce"
        ).fillna(0)

        billing["Units"] = pd.to_numeric(
            billing["Units"], errors="coerce"
        ).fillna(0)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Sales",
                f"₹{billing['Value'].sum():,.0f}"
            )

        with col2:
            st.metric(
                "Total Units",
                f"{billing['Units'].sum():,.0f}"
            )

        with col3:
            st.metric(
                "Billing Months",
                billing["Month"].nunique()
            )

        fig = px.bar(
            billing.sort_values("Month"),
            x="Month",
            y="Value",
            title="Monthly Outlet Sales",
            labels={
                "Month": "Month",
                "Value": "Sales Value (₹)"
            },
            text_auto=".2s"
        )

        fig.update_layout(
            plot_bgcolor="#FFFFFF",
            paper_bgcolor="#FFFFFF",
            font_color="#172554"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.dataframe(
            billing.sort_values("Month"),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No billing records are available for this outlet."
        )

    st.divider()

    # --------------------------------------
    # HISTORICAL VISITS
    # --------------------------------------

    st.subheader("Your Historical Visit Records")

    outlet_visits = bdm_visits[
        bdm_visits["Outlet Code"].astype(str) == str(selected_code)
    ].copy()

    if not outlet_visits.empty:

        st.metric(
            "Your Historical Visits",
            len(outlet_visits)
        )

        visit_columns = [
            "Visit ID",
            "BDM Name",
            "Visit Date",
            "Check In",
            "Duration (mins)",
            "Purpose",
            "Remarks"
        ]

        st.dataframe(
            outlet_visits[visit_columns],
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Imported historical records only. "
            "GPS verification was not recorded in this dataset."
        )

    else:

        st.info("No historical visits found for this outlet.")

    st.caption(
        "Outlet and billing information is based on imported source data."
    )
