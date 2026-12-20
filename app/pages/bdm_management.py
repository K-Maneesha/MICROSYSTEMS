
import streamlit as st
import pandas as pd

from app.data_loader import load_datasets


def show_bdm_management():

    st.title("BDM Management")
    st.caption("View and search Business Development Manager details.")

    data = load_datasets()

    bdms = data["bdms"].copy()
    visits = data["visits"].copy()

    # Calculate historical visit count
    visit_counts = (
        visits.groupby("BDM Code")
        .size()
        .reset_index(name="Historical Visits")
    )

    bdms = bdms.merge(
        visit_counts,
        on="BDM Code",
        how="left"
    )

    bdms["Historical Visits"] = (
        bdms["Historical Visits"].fillna(0).astype(int)
    )

    # Search
    search_text = st.text_input(
        "Search BDM",
        placeholder="Enter BDM name, code or territory"
    )

    filtered = bdms.copy()

    if search_text.strip():
        search_columns = ["BDM Code", "Name", "Territory"]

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

    # Summary
    col1, col2 = st.columns(2)

    col1.metric("Total BDMs", len(bdms))
    col2.metric("Matching BDMs", len(filtered))

    st.divider()

    st.subheader("BDM Directory")

    display_columns = [
        "BDM Code",
        "Name",
        "Territory",
        "Phone",
        "Joined",
        "Historical Visits"
    ]

    if filtered.empty:
        st.info("No BDM records found.")
    else:
        st.dataframe(
            filtered[display_columns],
            use_container_width=True,
            hide_index=True
        )

    st.caption(
        "BDM details are read from the original bdms.csv dataset. "
        "Historical visit counts are calculated from visit-log.csv."
    )
