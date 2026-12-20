
import streamlit as st

from app.services.auth import authenticate_user


def show_login_page():

    st.markdown(
        """
        <div style="text-align:center; padding:30px 0 15px 0;">
            <h1 style="color:#172554;">MICROSYSTEMS</h1>
            <h3 style="color:#475569;">Retail Field Operations Platform</h3>
            <p style="color:#64748b;">
                Secure Login Portal
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    _, center, _ = st.columns([1, 1.2, 1])

    with center:

        st.subheader("Sign In")

        with st.form("login_form"):

            username = st.text_input(
                "Username",
                placeholder="Enter your username"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            login_button = st.form_submit_button(
                "Login",
                use_container_width=True
            )

            if login_button:

                if not username or not password:
                    st.warning("Please enter username and password.")

                else:
                    user = authenticate_user(
                        username.strip(),
                        password
                    )

                    if user:

                        st.session_state["current_user"] = user

                        st.success("Login successful!")

                        st.rerun()

                    else:
                        st.error("Invalid username or password.")

        st.caption(
            "Authorized users only | Microsystems"
        )
