
import streamlit as st
import pandas as pd

from app.data_loader import load_datasets
from app.database.db import get_connection


def show_visit_monitoring():

    st.title("Visit Monitoring")
    st.caption("Monitor historical and newly recorded field visits.")

    data = load_datasets()

    historical_visits = data["visits"].copy()
    bdms = data["bdms"].copy()
    outlets = data["outlets"].copy()

    # --------------------------------------
    # HISTORICAL VISIT DATA
    # --------------------------------------

    historical_visits["Visit Source"] = "Historical"

    historical_visits["Visit Date"] = pd.to_datetime(
        historical_visits["Visit Date"],
        errors="coerce"
    )

    historical_visits["Duration (mins)"] = pd.to_numeric(
        historical_visits["Duration (mins)"],
        errors="coerce"
    )

    historical_visits["Visit Status"] = "Historical Record"
    historical_visits["GPS Verified"] = "Not Recorded"
    historical_visits["GPS Accuracy (m)"] = None
    historical_visits["Outlet Distance (m)"] = None
    historical_visits["Check Out"] = None

    # --------------------------------------
    # LOAD APPLICATION VISITS
    # --------------------------------------

    connection = get_connection()

    try:
        app_data = pd.read_sql_query(
            """
            SELECT
                visit_id,
                bdm_code,
                outlet_code,
                visit_date,
                check_in,
                check_out,
                duration_minutes,
                gps_verified,
                gps_accuracy,
                gps_distance,
                status
            FROM visits
            """,
            connection
        )

    finally:
        connection.close()

    # --------------------------------------
    # MAP BDM AND OUTLET NAMES
    # Avoid duplicate columns after merge
    # --------------------------------------

    bdm_name_map = dict(
        zip(bdms["BDM Code"], bdms["Name"])
    )

    outlet_name_map = dict(
        zip(outlets["Outlet Code"], outlets["Outlet Name"])
    )

    app_data["BDM Name"] = app_data["bdm_code"].map(
        bdm_name_map
    )

    app_data["Outlet Name"] = app_data["outlet_code"].map(
        outlet_name_map
    )

    # --------------------------------------
    # BUILD APPLICATION VISIT DATA
    # --------------------------------------

    new_visits = pd.DataFrame({
        "Visit ID": app_data["visit_id"],
        "BDM Code": app_data["bdm_code"],
        "BDM Name": app_data["BDM Name"],
        "Outlet Code": app_data["outlet_code"],
        "Outlet Name": app_data["Outlet Name"],
        "Visit Date": pd.to_datetime(
            app_data["visit_date"],
            errors="coerce"
        ),
        "Check In": app_data["check_in"],
        "Check Out": app_data["check_out"],
        "Duration (mins)": app_data["duration_minutes"],
        "GPS Verified": app_data["gps_verified"].map({
            1: "Yes",
            0: "No"
        }),
        "GPS Accuracy (m)": app_data["gps_accuracy"],
        "Outlet Distance (m)": app_data["gps_distance"],
        "Visit Status": app_data["status"],
        "Visit Source": "Application"
    })

    # --------------------------------------
    # STANDARD COLUMN STRUCTURE
    # --------------------------------------

    common_columns = [
        "Visit ID",
        "BDM Code",
        "BDM Name",
        "Outlet Code",
        "Outlet Name",
        "Visit Date",
        "Check In",
        "Check Out",
        "Duration (mins)",
        "GPS Verified",
        "GPS Accuracy (m)",
        "Outlet Distance (m)",
        "Visit Status",
        "Visit Source"
    ]

    historical_visits = historical_visits.reindex(
        columns=common_columns
    )

    new_visits = new_visits.reindex(
        columns=common_columns
    )

    # --------------------------------------
    # COMBINE VISIT RECORDS
    # --------------------------------------

    all_visits = pd.concat(
        [historical_visits, new_visits],
        ignore_index=True
    )

    all_visits["Visit Date"] = pd.to_datetime(
        all_visits["Visit Date"],
        errors="coerce"
    )

    # --------------------------------------
    # FILTERS
    # --------------------------------------

    st.subheader("Visit Filters")

    col1, col2 = st.columns(2)

    with col1:

        bdm_options = ["All BDMs"] + sorted(
            all_visits["BDM Name"]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

        selected_bdm = st.selectbox(
            "Filter by BDM",
            bdm_options
        )

    with col2:

        source_options = [
            "All Records",
            "Historical",
            "Application"
        ]

        selected_source = st.selectbox(
            "Visit Source",
            source_options
        )

    filtered = all_visits.copy()

    if selected_bdm != "All BDMs":

        filtered = filtered[
            filtered["BDM Name"] == selected_bdm
        ]

    if selected_source != "All Records":

        filtered = filtered[
            filtered["Visit Source"] == selected_source
        ]

    # --------------------------------------
    # VISIT OVERVIEW
    # --------------------------------------

    st.divider()
    st.subheader("Visit Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Records",
        f"{len(filtered):,}"
    )

    col2.metric(
        "Historical Visits",
        f"{(filtered['Visit Source'] == 'Historical').sum():,}"
    )

    col3.metric(
        "Application Visits",
        f"{(filtered['Visit Source'] == 'Application').sum():,}"
    )

    # --------------------------------------
    # VISIT RECORDS
    # --------------------------------------

    st.divider()
    st.subheader("Visit Records")

    display_data = filtered.copy()

    display_data["Visit Date"] = (
        display_data["Visit Date"].dt.strftime("%Y-%m-%d")
    )

    st.dataframe(
        display_data,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Historical records come from visit-log.csv. "
        "Application records come from the operational SQLite database. "
        "GPS verification is displayed only for application records."
    )
