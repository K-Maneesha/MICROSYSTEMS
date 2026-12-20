
import streamlit as st
import pandas as pd

from datetime import date

from streamlit_geolocation import streamlit_geolocation

from app.data_loader import load_datasets
from app.database.db import get_connection

from app.services.outlet_service import get_all_outlets
from app.services.visit_service import (
    create_visit,
    check_in,
    check_out,
    get_bdm_visits
)
from app.services.gps_service import verify_outlet_location
from app.services.checklist_service import (
    add_checklist_item,
    get_checklist,
    update_checklist_item,
    get_checklist_completion
)
from app.services.action_service import (
    create_action,
    get_visit_actions,
    update_action_status
)


def show_visit_management(user):

    st.title("Visit Management")
    st.caption("Field Visit Tracking | GPS Verification | Visit Records")

    bdm_code = user.get("bdm_code")

    if not bdm_code:
        st.error("BDM account mapping is unavailable.")
        return

    # ======================================
    # LOAD DATA
    # ======================================

    outlets = get_all_outlets()
    data = load_datasets()

    historical_visits = data["visits"].copy()

    bdm_history = historical_visits[
        historical_visits["BDM Code"].astype(str) == str(bdm_code)
    ]

    visited_codes = bdm_history["Outlet Code"].dropna().astype(str).unique()

    available_outlets = outlets[
        outlets["Outlet Code"].astype(str).isin(visited_codes)
    ].copy()

    st.info(
        "Outlet options are based on historical visits. "
        "The supplied dataset does not contain verified BDM outlet assignments."
    )

    # ======================================
    # VISIT SUMMARY
    # ======================================

    visits = get_bdm_visits(bdm_code)

    total_visits = len(visits)
    completed_visits = sum(
        1 for visit in visits if visit[14] == "Completed"
    )
    active_visits = sum(
        1 for visit in visits if visit[14] == "In Progress"
    )
    planned_visits = sum(
        1 for visit in visits if visit[14] == "Planned"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Visits", total_visits)
    col2.metric("Completed", completed_visits)
    col3.metric("In Progress", active_visits)
    col4.metric("Planned", planned_visits)

    st.divider()

    # ======================================
    # CREATE NEW VISIT
    # ======================================

    st.subheader("Create New Visit")

    if available_outlets.empty:

        st.warning(
            "No previously visited outlets are available for this BDM."
        )

    else:

        outlet_options = {
            f"{row['Outlet Name']} ({row['Outlet Code']})": row["Outlet Code"]
            for _, row in available_outlets.iterrows()
        }

        with st.form("create_visit_form"):

            selected_outlet = st.selectbox(
                "Select Outlet",
                list(outlet_options.keys())
            )

            visit_date = st.date_input(
                "Visit Date",
                value=date.today()
            )

            create_button = st.form_submit_button(
                "Create Visit",
                use_container_width=True
            )

            if create_button:

                try:

                    outlet_code = outlet_options[selected_outlet]

                    visit_id = create_visit(
                        bdm_code,
                        outlet_code,
                        visit_date.isoformat()
                    )

                    st.success(
                        f"Visit created successfully. Visit ID: {visit_id}"
                    )

                    st.rerun()

                except Exception as error:

                    st.error(f"Unable to create visit: {error}")

    st.divider()

    # ======================================
    # SELECT EXISTING VISIT
    # ======================================

    st.subheader("Manage Visits")

    visits = get_bdm_visits(bdm_code)

    if not visits:

        st.info("No application visits available.")

    else:

        visit_options = {}

        for visit in visits:

            visit_id = visit[0]
            outlet_code = visit[2]
            visit_date = visit[3]
            status = visit[14]

            outlet_match = outlets[
                outlets["Outlet Code"].astype(str) == str(outlet_code)
            ]

            outlet_name = (
                outlet_match.iloc[0]["Outlet Name"]
                if not outlet_match.empty
                else "Unknown Outlet"
            )

            label = (
                f"Visit #{visit_id} | {outlet_name} | "
                f"{visit_date} | {status}"
            )

            visit_options[label] = visit_id

        selected_visit_label = st.selectbox(
            "Select Visit",
            list(visit_options.keys())
        )

        selected_visit_id = visit_options[selected_visit_label]

        selected_visit = next(
            visit for visit in visits
            if visit[0] == selected_visit_id
        )

        outlet_code = selected_visit[2]

        outlet_match = outlets[
            outlets["Outlet Code"].astype(str) == str(outlet_code)
        ]

        st.divider()

        # ==================================
        # OUTLET DETAILS
        # ==================================

        st.subheader("Outlet Information")

        if not outlet_match.empty:

            outlet = outlet_match.iloc[0]

            c1, c2, c3 = st.columns(3)

            c1.write(f"**Outlet:** {outlet['Outlet Name']}")
            c2.write(f"**Town:** {outlet['Town']}")
            c3.write(f"**Outlet Code:** {outlet_code}")

            c1.write(f"**Owner:** {outlet['Owner Name']}")
            c2.write(f"**Phone:** {outlet['Phone']}")
            c3.write(f"**Status:** {outlet['Status']}")

        # ==================================
        # GPS VERIFICATION
        # ==================================

        st.divider()
        st.subheader("GPS Location Verification")

        if selected_visit[14] == "Planned":

            if outlet_match.empty:

                st.error("Outlet information is unavailable.")

            else:

                outlet_lat = outlet_match.iloc[0]["Latitude"]
                outlet_lon = outlet_match.iloc[0]["Longitude"]

                if pd.isna(outlet_lat) or pd.isna(outlet_lon):

                    st.warning(
                        "Registered outlet coordinates are unavailable. "
                        "GPS verification cannot be performed."
                    )

                else:

                    st.caption(
                        "Allow browser location permission when requested."
                    )

                    location = streamlit_geolocation()

                    if location and location.get("latitude") is not None:

                        if st.button(
                            "Verify GPS Location",
                            use_container_width=True,
                            key=f"verify_gps_{selected_visit_id}"
                        ):

                            result = verify_outlet_location(
                                location.get("latitude"),
                                location.get("longitude"),
                                outlet_lat,
                                outlet_lon,
                                location.get("accuracy")
                            )

                            st.session_state[
                                f"gps_result_{selected_visit_id}"
                            ] = result

                    gps_result = st.session_state.get(
                        f"gps_result_{selected_visit_id}"
                    )

                    if gps_result:

                        if gps_result["verified"]:

                            st.success(gps_result["message"])

                        else:

                            st.error(gps_result["message"])

                        col1, col2 = st.columns(2)

                        col1.metric(
                            "GPS Accuracy",
                            f"{gps_result['accuracy']} m"
                            if gps_result["accuracy"] is not None
                            else "Unavailable"
                        )

                        col2.metric(
                            "Outlet Distance",
                            f"{gps_result['distance']} m"
                            if gps_result["distance"] is not None
                            else "Unavailable"
                        )

                        if st.button(
                            "Check In",
                            use_container_width=True,
                            disabled=not gps_result["verified"],
                            key=f"checkin_{selected_visit_id}"
                        ):

                            try:

                                check_in(
                                    selected_visit_id,
                                    gps_result["verified"],
                                    gps_result["accuracy"],
                                    gps_result["distance"]
                                )

                                st.success("Check-in successful!")
                                st.rerun()

                            except Exception as error:

                                st.error(str(error))

                    else:

                        st.info("Capture your current location to verify GPS.")

        elif selected_visit[14] == "In Progress":

            st.success("Visit is currently in progress.")

            st.write(f"Check-in Time: {selected_visit[4]}")

        elif selected_visit[14] == "Completed":

            st.success("This visit has been completed.")

            st.write(f"Check-in: {selected_visit[4]}")
            st.write(f"Check-out: {selected_visit[5]}")
            st.write(f"Duration: {selected_visit[6]} minutes")

        # ==================================
        # VISIT CHECKLIST
        # ==================================

        st.divider()
        st.subheader("Visit Checklist")

        checklist = get_checklist(selected_visit_id)

        completion = get_checklist_completion(selected_visit_id)

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Items", completion["total"])
        col2.metric("Completed", completion["completed"])
        col3.metric(
            "Completion",
            f"{completion['completion_percentage']}%"
        )

        st.progress(
            completion["completion_percentage"] / 100
        )

        if selected_visit[14] != "Completed":

            with st.form("add_checklist_form"):

                checklist_item = st.text_input(
                    "New Checklist Item",
                    placeholder="Example: Check stock availability"
                )

                add_item = st.form_submit_button("Add Checklist Item")

                if add_item:

                    try:

                        add_checklist_item(
                            selected_visit_id,
                            checklist_item
                        )

                        st.success("Checklist item added.")
                        st.rerun()

                    except Exception as error:

                        st.error(str(error))

        if checklist:

            for item in checklist:

                checklist_id = item[0]
                item_name = item[1]
                is_completed = bool(item[2])

                checked = st.checkbox(
                    item_name,
                    value=is_completed,
                    key=f"checklist_{checklist_id}",
                    disabled=selected_visit[14] == "Completed"
                )

                if checked != is_completed:

                    update_checklist_item(
                        checklist_id,
                        checked
                    )

                    st.rerun()

        else:

            st.info("No checklist items added yet.")

        # ==================================
        # DISCUSSION AND VISIT DETAILS
        # ==================================

        st.divider()
        st.subheader("Visit Discussion & Business Details")

        if selected_visit[14] != "Completed":

            with st.form("visit_details_form"):

                discussion = st.text_area(
                    "Discussion with Outlet",
                    value=selected_visit[10] or ""
                )

                blockers = st.text_area(
                    "Challenges / Blockers",
                    value=selected_visit[11] or ""
                )

                payment = st.number_input(
                    "Payment Collected (₹)",
                    min_value=0.0,
                    value=float(selected_visit[12] or 0),
                    step=100.0
                )

                next_order = st.text_area(
                    "Next Order Details",
                    value=selected_visit[13] or ""
                )

                save_details = st.form_submit_button(
                    "Save Visit Details",
                    use_container_width=True
                )

                if save_details:

                    connection = get_connection()

                    try:

                        connection.execute(
                            """
                            UPDATE visits
                            SET discussion = ?,
                                blockers = ?,
                                payment_collected = ?,
                                next_order = ?
                            WHERE visit_id = ? AND bdm_code = ?
                            """,
                            (
                                discussion,
                                blockers,
                                payment,
                                next_order,
                                selected_visit_id,
                                bdm_code
                            )
                        )

                        connection.commit()

                        st.success("Visit details saved.")
                        st.rerun()

                    except Exception as error:

                        connection.rollback()
                        st.error(str(error))

                    finally:

                        connection.close()

        # ==================================
        # ACTION ITEMS
        # ==================================

        st.divider()
        st.subheader("Follow-up Actions")

        if selected_visit[14] != "Completed":

            with st.form("create_action_form"):

                action_description = st.text_input(
                    "Action Description"
                )

                assigned_to = st.text_input(
                    "Assigned To"
                )

                due_date = st.date_input(
                    "Due Date",
                    value=date.today(),
                    key=f"action_due_{selected_visit_id}"
                )

                create_action_button = st.form_submit_button(
                    "Create Action"
                )

                if create_action_button:

                    try:

                        create_action(
                            selected_visit_id,
                            action_description,
                            assigned_to or None,
                            due_date.isoformat()
                        )

                        st.success("Follow-up action created.")
                        st.rerun()

                    except Exception as error:

                        st.error(str(error))

        actions = get_visit_actions(selected_visit_id)

        if actions:

            for action in actions:

                action_id = action[0]
                description = action[2]
                assignee = action[3]
                action_due_date = action[4]
                action_status = action[5]

                with st.expander(description):

                    st.write(f"Assigned To: {assignee or 'Not assigned'}")
                    st.write(f"Due Date: {action_due_date or 'Not specified'}")

                    new_status = st.selectbox(
                        "Status",
                        ["Pending", "In Progress", "Completed"],
                        index=[
                            "Pending",
                            "In Progress",
                            "Completed"
                        ].index(action_status),
                        key=f"action_status_{action_id}",
                        disabled=selected_visit[14] == "Completed"
                    )

                    if (
                        new_status != action_status
                        and selected_visit[14] != "Completed"
                    ):

                        if st.button(
                            "Update Action",
                            key=f"update_action_{action_id}"
                        ):

                            update_action_status(
                                action_id,
                                new_status
                            )

                            st.success("Action updated.")
                            st.rerun()

        else:

            st.info("No follow-up actions recorded.")

        # ==================================
        # CHECK OUT
        # ==================================

        st.divider()
        st.subheader("Complete Visit")

        if selected_visit[14] == "In Progress":

            if completion["pending"] > 0:

                st.warning(
                    "Complete all checklist items before checking out."
                )

            if st.button(
                "Check Out",
                use_container_width=True,
                disabled=completion["pending"] > 0,
                key=f"checkout_{selected_visit_id}"
            ):

                try:

                    check_out(selected_visit_id)

                    st.success("Visit completed successfully!")
                    st.rerun()

                except Exception as error:

                    st.error(str(error))

        elif selected_visit[14] == "Planned":

            st.info("Complete GPS verification and Check-in first.")

        else:

            st.info("This visit is already completed.")

    # ======================================
    # VISIT HISTORY
    # ======================================

    st.divider()
    st.subheader("My Visit History")

    visits = get_bdm_visits(bdm_code)

    if visits:

        history_rows = []

        for visit in visits:

            outlet_match = outlets[
                outlets["Outlet Code"].astype(str) == str(visit[2])
            ]

            outlet_name = (
                outlet_match.iloc[0]["Outlet Name"]
                if not outlet_match.empty
                else "Unknown Outlet"
            )

            history_rows.append({
                "Visit ID": visit[0],
                "Outlet Code": visit[2],
                "Outlet Name": outlet_name,
                "Visit Date": visit[3],
                "Check In": visit[4],
                "Check Out": visit[5],
                "Duration (mins)": visit[6],
                "GPS Verified": (
                    "Yes" if visit[7] else "No"
                ),
                "Status": visit[14]
            })

        history_df = pd.DataFrame(history_rows)

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No visit history available.")
