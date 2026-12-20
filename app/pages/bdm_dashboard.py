
import streamlit as st
from datetime import date

from app.services.performance_service import (
    get_bdm_visit_performance
)

from app.services.beat_plan_service import (
    get_bdm_beat_plan
)


def show_bdm_dashboard(user):

    bdm_code = user.get("bdm_code")

    st.title("BDM Dashboard")
    st.caption("Retail Field Operations | BDM Workspace")

    if not bdm_code:
        st.warning(
            "Your BDM code is not linked to this account. "
            "Please contact the administrator."
        )
        return

    st.write(f"Welcome, {user['username']}")
    st.write(f"BDM Code: {bdm_code}")

    st.divider()

    # Historical visit performance
    performance = get_bdm_visit_performance(bdm_code)

    # Today's beat plan
    today = date.today().isoformat()

    beat_plan = get_bdm_beat_plan(
        bdm_code,
        today
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Historical Visits",
            performance["total_visits"]
        )

    with col2:
        st.metric(
            "Today's Planned Outlets",
            len(beat_plan)
        )

    with col3:
        st.metric(
            "Average Visit Duration",
            f"{performance['average_duration']:.1f} mins"
        )

    st.divider()

    st.subheader("Today's Beat Plan")

    if beat_plan:

        for plan in beat_plan:

            st.write(
                f"**Sequence {plan[4]}** | "
                f"Outlet Code: {plan[2]} | "
                f"Status: {plan[5]}"
            )

    else:
        st.info(
            "No outlets have been added to today's beat plan."
        )

    st.divider()

    st.subheader("My Workspaces")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### My Outlets")
        st.write(
            "Search outlets and review their business details "
            "and billing performance."
        )

    with col2:
        st.markdown("### Visit Management")
        st.write(
            "Manage outlet visits, GPS verification, "
            "checklists and follow-up actions."
        )

    st.caption(
        "Historical visit metrics are based on imported visit records."
    )
