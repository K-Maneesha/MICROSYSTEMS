
import sys
from pathlib import Path

# ==========================================
# PROJECT ROOT PATH
# STREAMLIT CLOUD IMPORT FIX
# ==========================================

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


import streamlit as st

# ==========================================
# IMPORT APPLICATION MODULES
# ==========================================

from app.database.db import initialize_database, get_connection
from app.services.auth import create_user

from app.pages.login import show_login_page
from app.pages.bdm_dashboard import show_bdm_dashboard
from app.pages.management_dashboard import show_management_dashboard
from app.pages.bdm_management import show_bdm_management
from app.pages.outlet_management import show_outlet_management
from app.pages.visit_monitoring import show_visit_monitoring
from app.pages.visit_management import show_visit_management
from app.pages.billing_management import show_billing_management
from app.pages.user_management import show_user_management
from app.pages.my_outlets import show_my_outlets
from app.pages.beat_plan import show_beat_plan


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Microsystems | Retail Field Operations",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

initialize_database()


# ==========================================
# ADMIN ACCOUNT INITIALIZATION
# ==========================================

def initialize_admin_account():

    try:
        admin_username = st.secrets["ADMIN_USERNAME"]
        admin_password = st.secrets["ADMIN_PASSWORD"]

    except (KeyError, FileNotFoundError):
        return

    connection = get_connection()

    try:
        existing_admin = connection.execute(
            """
            SELECT user_id
            FROM users
            WHERE username = ?
            """,
            (admin_username,)
        ).fetchone()

    finally:
        connection.close()

    if existing_admin is None:

        create_user(
            username=admin_username,
            password=admin_password,
            role="Admin"
        )


initialize_admin_account()


# ==========================================
# APPLICATION STYLING
# ==========================================

def apply_app_styles():

    st.markdown(
        """
<style>

.stApp {
    background-color: #F1F5F9;
    color: #172B4D;
    font-size: 16px;
}

[data-testid="stMain"] {
    background-color: #F1F5F9;
}

.block-container {
    max-width: 1550px;
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
}

h1 {
    color: #102A43 !important;
    font-size: 2.1rem !important;
    font-weight: 800 !important;
}

h2 {
    color: #163A5F !important;
    font-size: 1.65rem !important;
    font-weight: 750 !important;
}

h3 {
    color: #1E4976 !important;
    font-size: 1.3rem !important;
    font-weight: 700 !important;
}

h4 {
    color: #1E4976 !important;
    font-weight: 700 !important;
}

[data-testid="stMain"] p,
[data-testid="stMain"] label {
    color: #334E68;
    font-size: 15px;
}

/* TOP HEADER */

.top-header {
    background: linear-gradient(110deg, #102A43, #174A73, #176B87);
    padding: 20px 26px;
    border-radius: 14px;
    margin-bottom: 25px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    box-shadow: 0 5px 15px rgba(16, 42, 67, 0.13);
}

.brand-title {
    color: #FFFFFF;
    font-size: 25px;
    font-weight: 850;
    letter-spacing: 1.2px;
}

.brand-subtitle {
    color: #D6EAF4;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 1.5px;
    margin-top: 5px;
}

.header-user {
    text-align: right;
    color: #D6EAF4;
    font-size: 13px;
    font-weight: 650;
}

.header-user-name {
    color: #FFFFFF;
    font-size: 18px;
    font-weight: 800;
    margin-top: 4px;
}

.header-role {
    color: #BDE7F2;
    font-size: 13px;
    margin-top: 3px;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #D9E2EC;
}

section[data-testid="stSidebar"] > div {
    padding: 1.2rem 0.9rem;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label {
    color: #334E68 !important;
    font-size: 15px !important;
}

.sidebar-section-title {
    color: #176B87;
    font-size: 12px;
    font-weight: 850;
    letter-spacing: 1.2px;
    margin-top: 15px;
    margin-bottom: 10px;
}

.sidebar-portal {
    background: #EAF4FA;
    border-left: 4px solid #176B87;
    padding: 13px;
    border-radius: 8px;
    margin: 10px 0 16px 0;
    color: #163A5F;
    font-weight: 750;
    font-size: 15px;
}

/* SIDEBAR RADIO */

section[data-testid="stSidebar"] [data-testid="stRadio"] {
    width: 100% !important;
    max-width: 100% !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
    margin: 0 !important;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] [data-testid="stWidgetLabel"] {
    display: none !important;
    height: 0 !important;
    min-height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] {
    width: 100% !important;
    display: flex !important;
    flex-direction: column !important;
    gap: 10px !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
    margin: 0 !important;
}

/* MENU BOXES */

section[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] > label {
    width: 100% !important;
    min-width: 100% !important;
    max-width: 100% !important;
    box-sizing: border-box !important;
    display: flex !important;
    align-items: center !important;
    background: #EFF6FB !important;
    border: 1px solid #D5E3EF !important;
    border-radius: 10px !important;
    padding: 13px 15px !important;
    margin: 0 !important;
    transition: all 0.2s ease;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] > label p {
    color: #173B5E !important;
    font-size: 16px !important;
    font-weight: 700 !important;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] > label:hover {
    background: #DCECF7 !important;
    border-color: #4B91B5 !important;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] > label:has(input:checked) {
    background: #123B5D !important;
    border: 1px solid #123B5D !important;
    border-radius: 10px !important;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] > label:has(input:checked) p {
    color: #FFFFFF !important;
    font-size: 16px !important;
    font-weight: 800 !important;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] > label:has(input:checked) svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

/* LOGOUT BUTTON */

section[data-testid="stSidebar"] .stButton,
section[data-testid="stSidebar"] .stButton button {
    width: 100% !important;
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 20px;
    border: 1px solid #DCE6EF;
    border-radius: 12px;
    box-shadow: 0 3px 9px rgba(16, 42, 67, 0.05);
}

[data-testid="stMetricLabel"] {
    color: #526D82 !important;
    font-size: 14px !important;
    font-weight: 650 !important;
}

[data-testid="stMetricValue"] {
    color: #123B5D !important;
    font-size: 27px !important;
    font-weight: 850 !important;
}

/* INPUT FIELDS */

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: #FFFFFF !important;
    color: #172B4D !important;
    border: 1px solid #B8C9D9 !important;
    border-radius: 8px !important;
    font-size: 15px !important;
}

[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #172B4D !important;
    border-color: #B8C9D9 !important;
    border-radius: 8px !important;
}

/* BUTTONS */

.stButton button,
.stFormSubmitButton button,
[data-testid="stFormSubmitButton"] button {
    background-color: #176B87 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #176B87 !important;
    border-radius: 8px;
    font-size: 16px !important;
    font-weight: 750 !important;
    padding: 10px 17px;
    transition: 0.2s ease;
}

.stButton button *,
.stFormSubmitButton button *,
[data-testid="stFormSubmitButton"] button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-weight: 750 !important;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background-color: #104D69 !important;
    border-color: #104D69 !important;
    color: #FFFFFF !important;
}

/* TABLES AND FORMS */

[data-testid="stForm"],
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE6EF;
    border-radius: 10px;
}

[data-testid="stDataFrame"] {
    padding: 5px;
}

/* ALERTS AND DIVIDERS */

[data-testid="stAlert"] {
    border-radius: 9px;
}

hr {
    border-color: #D9E2EC;
}

/* FOOTER */

.app-footer {
    text-align: center;
    color: #627D98;
    font-size: 13px;
    padding: 22px 10px;
    margin-top: 40px;
    border-top: 1px solid #D9E2EC;
    line-height: 1.8;
}

.app-footer strong {
    color: #176B87;
    font-size: 15px;
    font-weight: 850;
}

/* RESPONSIVE */

@media (max-width: 700px) {
    .top-header {
        padding: 15px;
        flex-direction: column;
        align-items: flex-start;
        gap: 14px;
    }

    .header-user {
        text-align: left;
    }

    .brand-title {
        font-size: 21px;
    }
}

</style>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# TOP APPLICATION HEADER
# ==========================================

def show_top_header(user=None):

    username = "Welcome"
    role = "Login Portal"

    if user:
        username = str(user.get("username", "User"))
        role = str(user.get("role", "User"))

    header_html = (
        '<div class="top-header">'
        '<div>'
        '<div class="brand-title">MICROSYSTEMS</div>'
        '<div class="brand-subtitle">RETAIL FIELD OPERATIONS</div>'
        '</div>'
        '<div class="header-user">'
        'LOGGED IN USER'
        f'<div class="header-user-name">{username}</div>'
        f'<div class="header-role">{role} Portal</div>'
        '</div>'
        '</div>'
    )

    st.markdown(header_html, unsafe_allow_html=True)


# ==========================================
# SIDEBAR BRANDING
# ==========================================

def show_sidebar_branding():

    sidebar_html = (
        '<div style="padding:12px 5px;text-align:center;">'
        '<div style="color:#123B5D;font-size:21px;'
        'font-weight:900;letter-spacing:1px;">'
        'MICROSYSTEMS'
        '</div>'
        '<div style="color:#1684A5;font-size:11px;'
        'font-weight:750;letter-spacing:1.2px;margin-top:5px;">'
        'FIELD OPERATIONS'
        '</div>'
        '</div>'
    )

    st.sidebar.markdown(
        sidebar_html,
        unsafe_allow_html=True
    )

    st.sidebar.divider()


# ==========================================
# SIDEBAR LOGOUT
# ==========================================

def show_logout():

    if st.sidebar.button(
        "Logout",
        use_container_width=True,
        key="logout_button"
    ):

        st.session_state.pop("current_user", None)
        st.session_state.pop("bdm_navigation", None)
        st.session_state.pop("admin_navigation", None)

        st.rerun()


# ==========================================
# APPLICATION FOOTER
# ==========================================

def show_footer():

    footer_html = (
        '<div class="app-footer">'
        '<strong>MICROSYSTEMS</strong>'
        '<br>'
        'Retail Field Operations Platform'
        '<br>'
        'Business Operations Management System'
        '<br><br>'
        '© 2026 Microsystems'
        '</div>'
    )

    st.markdown(
        footer_html,
        unsafe_allow_html=True
    )


# ==========================================
# MAIN APPLICATION
# ==========================================

def run_application():

    apply_app_styles()

    if "current_user" not in st.session_state:

        show_top_header()
        show_login_page()
        return

    user = st.session_state["current_user"]

    if not isinstance(user, dict):

        st.session_state.pop("current_user", None)
        st.rerun()

    show_top_header(user)
    show_sidebar_branding()

    role = str(user.get("role", "")).strip()

    # ======================================
    # BDM PORTAL
    # ======================================

    if role == "BDM":

        st.sidebar.markdown(
            '<div class="sidebar-section-title">'
            'FIELD OPERATIONS'
            '</div>',
            unsafe_allow_html=True
        )

        st.sidebar.markdown(
            '<div class="sidebar-portal">BDM Portal</div>',
            unsafe_allow_html=True
        )

        selected_page = st.sidebar.radio(
            "",
            [
                "Dashboard",
                "My Outlets",
                "Weekly Beat Plan",
                "Visit Management"
            ],
            label_visibility="collapsed",
            key="bdm_navigation"
        )

        show_logout()

        if selected_page == "Dashboard":
            show_bdm_dashboard(user)

        elif selected_page == "My Outlets":
            show_my_outlets(user)

        elif selected_page == "Weekly Beat Plan":
            show_beat_plan(user)

        elif selected_page == "Visit Management":
            show_visit_management(user)

    # ======================================
    # ADMIN PORTAL
    # ======================================

    elif role == "Admin":

        st.sidebar.markdown(
            '<div class="sidebar-section-title">'
            'MANAGEMENT OPERATIONS'
            '</div>',
            unsafe_allow_html=True
        )

        st.sidebar.markdown(
            '<div class="sidebar-portal">'
            'Management Portal'
            '</div>',
            unsafe_allow_html=True
        )

        selected_page = st.sidebar.radio(
            "",
            [
                "Management Dashboard",
                "BDM Management",
                "Outlet Management",
                "Visit Monitoring",
                "Billing & Collections",
                "User Management"
            ],
            label_visibility="collapsed",
            key="admin_navigation"
        )

        show_logout()

        if selected_page == "Management Dashboard":
            show_management_dashboard()

        elif selected_page == "BDM Management":
            show_bdm_management()

        elif selected_page == "Outlet Management":
            show_outlet_management()

        elif selected_page == "Visit Monitoring":
            show_visit_monitoring()

        elif selected_page == "Billing & Collections":
            show_billing_management()

        elif selected_page == "User Management":
            show_user_management()

    else:

        st.error(
            "Invalid user role. Please contact the administrator."
        )

        st.stop()

    show_footer()


# ==========================================
# HIDE DEFAULT STREAMLIT NAVIGATION
# ==========================================

navigation = st.navigation(
    [
        st.Page(
            run_application,
            title="Microsystems",
            icon=":material/home:",
            default=True
        )
    ],
    position="hidden"
)

navigation.run()
