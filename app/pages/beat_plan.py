
import streamlit as st
import pandas as pd

from datetime import date

from app.data_loader import load_datasets

from app.services.beat_plan_service import (
    create_beat_plan,
    get_bdm_beat_plan,
    update_beat_plan_status
)


def show_beat_plan(user):

    st.title("Weekly Beat Plan")
    st.caption("Plan and manage your daily outlet visits.")

    bdm_code = user.get("bdm_code")

    if not bdm_code:
        st.warning("BDM code is not linked to this account.")
        return

    st.divider()

    # --------------------------------------
    # LOAD BDM HISTORICAL OUTLET DATA
    # --------------------------------------

    data = load_datasets()

    all_outlets = data["outlets"].copy()
    all_visits = data["visits"].copy()

    bdm_visits = all_visits[
        all_visits["BDM Code"].astype(str) == str(bdm_code)
    ]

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

    if outlets.empty:
        st.info(
            "No outlets are linked through historical visit records "
            "for this BDM."
        )
        return

    st.caption(
        "Outlet options are based on historical visit records, "
        "not verified ownership assignments."
    )

    # --------------------------------------
    # DATE SELECTION
    # --------------------------------------

    selected_date = st.date_input(
        "Select Visit Date",
        value=date.today()
    )

    plan_date = selected_date.isoformat()

    st.divider()

    # --------------------------------------
    # ADD OUTLET TO BEAT PLAN
    # --------------------------------------

    st.subheader("Add Outlet to Beat Plan")

    outlet_options = outlets["Outlet Code"].astype(str).tolist()

    outlet_name_map = dict(
        zip(
            outlets["Outlet Code"].astype(str),
            outlets["Outlet Name"].fillna("Unknown Outlet")
        )
    )

    with st.form("beat_plan_form"):

        selected_outlet = st.selectbox(
            "Select Outlet",
            outlet_options,
            format_func=lambda code: (
                f"{code} - {outlet_name_map.get(code, 'Unknown Outlet')}"
            )
        )

        sequence = st.number_input(
            "Visit Sequence",
            min_value=1,
            step=1
        )

        submit = st.form_submit_button(
            "Add to Beat Plan",
            use_container_width=True
        )

        if submit:

            try:

                existing_plans = get_bdm_beat_plan(
                    bdm_code,
                    plan_date
                )

                already_added = any(
                    str(plan[2]) == str(selected_outlet)
                    for plan in existing_plans
                )

                sequence_exists = any(
                    int(plan[4]) == int(sequence)
                    for plan in existing_plans
                )

                if already_added:

                    st.warning(
                        "This outlet is already in the selected day's plan."
                    )

                elif sequence_exists:

                    st.warning(
                        "This visit sequence is already used. "
                        "Choose another sequence number."
                    )

                else:

                    create_beat_plan(
                        bdm_code,
                        selected_outlet,
                        plan_date,
                        int(sequence)
                    )

                    st.success("Outlet added to beat plan.")

                    st.rerun()

            except Exception as error:

                st.error(
                    f"Unable to add outlet: {error}"
                )

    st.divider()

    # --------------------------------------
    # DISPLAY BEAT PLAN
    # --------------------------------------

    st.subheader("Planned Outlet Visits")

    plans = get_bdm_beat_plan(
        bdm_code,
        plan_date
    )

    if not plans:

        st.info("No outlets planned for this date.")

        return

    plan_data = []

    for plan in plans:

        outlet = outlets[
            outlets["Outlet Code"].astype(str) == str(plan[2])
        ]

        outlet_name = (
            outlet.iloc[0]["Outlet Name"]
            if not outlet.empty
            else "Unknown Outlet"
        )

        town = (
            outlet.iloc[0]["Town"]
            if not outlet.empty
            else "Unknown"
        )

        plan_data.append({
            "Sequence": plan[4],
            "Outlet Code": plan[2],
            "Outlet Name": outlet_name,
            "Town": town,
            "Status": plan[5]
        })

    plan_df = pd.DataFrame(plan_data)

    st.dataframe(
        plan_df,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------
    # PLAN SUMMARY
    # --------------------------------------

    total_plans = len(plans)

    completed = sum(
        1 for plan in plans if plan[5] == "Completed"
    )

    skipped = sum(
        1 for plan in plans if plan[5] == "Skipped"
    )

    pending = total_plans - completed - skipped

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Planned", total_plans)
    col2.metric("Completed", completed)
    col3.metric("Pending", pending)
    col4.metric("Skipped", skipped)

    st.divider()

    # --------------------------------------
    # UPDATE PLAN STATUS
    # --------------------------------------

    st.subheader("Update Visit Plan Status")

    plan_options = {
        f"Sequence {plan[4]} - {plan[2]}": plan[0]
        for plan in plans
    }

    selected_plan = st.selectbox(
        "Select Planned Outlet",
        list(plan_options.keys())
    )

    new_status = st.selectbox(
        "Update Status",
        ["Planned", "Completed", "Skipped"]
    )

    if st.button(
        "Update Plan Status",
        use_container_width=True
    ):

        try:

            update_beat_plan_status(
                plan_options[selected_plan],
                new_status
            )

            st.success("Beat plan status updated.")

            st.rerun()

        except Exception as error:

            st.error(
                f"Unable to update status: {error}"
            )

    st.caption(
        "Beat plans are stored separately from imported historical visit records."
    )
