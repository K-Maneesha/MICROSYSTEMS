
import streamlit as st
import pandas as pd

from app.data_loader import load_datasets
from app.database.db import get_connection
from app.services.auth import create_user, hash_password


def show_user_management():

    st.title("User Management")
    st.caption("Create and manage BDM login accounts.")

    data = load_datasets()
    bdms = data["bdms"].copy()

    connection = get_connection()

    try:
        users = pd.read_sql_query(
            """
            SELECT
                user_id,
                username,
                role,
                bdm_code,
                is_active
            FROM users
            ORDER BY user_id DESC
            """,
            connection
        )
    finally:
        connection.close()

    st.divider()

    # ======================================
    # CREATE BDM ACCOUNT
    # ======================================

    st.subheader("Create BDM Login Account")

    bdm_options = {
        f"{row['Name']} ({row['BDM Code']})": (
            row["BDM Code"],
            row["Name"]
        )
        for _, row in bdms.iterrows()
    }

    with st.form("create_bdm_account"):

        selected_bdm = st.selectbox(
            "Select BDM",
            list(bdm_options.keys())
        )

        submit = st.form_submit_button(
            "Create BDM Account",
            use_container_width=True
        )

        if submit:

            bdm_code, bdm_name = bdm_options[selected_bdm]

            username = str(bdm_name).strip()
            password = username.split()[0] + "@12345"

            existing_account = users[
                users["bdm_code"].astype(str) == str(bdm_code)
            ]

            if not existing_account.empty:

                st.warning(
                    "An account already exists for this BDM."
                )

            else:

                try:

                    create_user(
                        username=username,
                        password=password,
                        role="BDM",
                        bdm_code=bdm_code
                    )

                    st.success("BDM account created successfully.")

                    st.info(f"Username: {username}")
                    st.info(f"Initial Password: {password}")

                    st.warning(
                        "Share these credentials securely. "
                        "The BDM should change the initial password "
                        "after the first login."
                    )

                    st.rerun()

                except Exception as error:

                    st.error(
                        f"Unable to create account: {error}"
                    )

    st.divider()

    # ======================================
    # USER ACCOUNT DIRECTORY
    # ======================================

    st.subheader("User Account Directory")

    if users.empty:

        st.info("No user accounts found.")

    else:

        display_users = users.copy()

        display_users["Role"] = display_users["role"]

        display_users["Account Status"] = (
            display_users["is_active"]
            .map({1: "Active", 0: "Inactive"})
        )

        display_users["BDM Name"] = display_users["bdm_code"].map(
            dict(zip(bdms["BDM Code"], bdms["Name"]))
        )

        st.dataframe(
            display_users[
                [
                    "user_id",
                    "username",
                    "Role",
                    "bdm_code",
                    "BDM Name",
                    "Account Status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # ======================================
    # ACTIVATE / DEACTIVATE ACCOUNT
    # ======================================

    st.subheader("Manage Account Status")

    if users.empty:

        st.info("No accounts available to manage.")

    else:

        account_options = {
            f"{row['username']} (User ID: {row['user_id']})": row["user_id"]
            for _, row in users.iterrows()
        }

        selected_account = st.selectbox(
            "Select Account",
            list(account_options.keys())
        )

        selected_user_id = account_options[selected_account]

        selected_user = users[
            users["user_id"] == selected_user_id
        ].iloc[0]

        current_status = int(selected_user["is_active"])

        new_status = st.selectbox(
            "Account Status",
            ["Active", "Inactive"],
            index=0 if current_status == 1 else 1
        )

        if st.button(
            "Update Account Status",
            use_container_width=True
        ):

            if selected_user["role"] == "Admin":

                st.error(
                    "Admin account status cannot be changed here."
                )

            else:

                connection = get_connection()

                try:

                    connection.execute(
                        """
                        UPDATE users
                        SET is_active = ?
                        WHERE user_id = ?
                        """,
                        (
                            1 if new_status == "Active" else 0,
                            selected_user_id
                        )
                    )

                    connection.commit()

                    st.success("Account status updated.")

                    st.rerun()

                except Exception as error:

                    connection.rollback()

                    st.error(
                        f"Unable to update account: {error}"
                    )

                finally:

                    connection.close()
