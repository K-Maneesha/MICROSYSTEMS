
def apply_custom_styles():
    import streamlit as st

    st.markdown(
        """
        <style>
        .stApp {
            background-color: #f5f7fb;
            color: #1e293b;
        }

        [data-testid="stSidebar"] {
            background-color: #172554;
        }

        [data-testid="stSidebar"] * {
            color: #ffffff;
        }

        [data-testid="stSidebar"] [data-testid="stAlert"] {
            background-color: #ffffff;
            border: 1px solid #cbd5e1;
        }

        [data-testid="stSidebar"] [data-testid="stAlert"] * {
            color: #172554 !important;
        }

        .main-title {
            font-size: 30px;
            font-weight: 700;
            color: #172554;
            margin-bottom: 5px;
        }

        .subtitle {
            color: #64748b;
            font-size: 14px;
        }

        .section-title {
            font-size: 21px;
            font-weight: 600;
            color: #1e293b;
            margin-top: 20px;
        }

        .info-card {
            background-color: white;
            color: #1e293b;
            padding: 20px;
            border-radius: 12px;
            border: 1px solid #e2e8f0;
            margin-bottom: 12px;
        }

        .status-success {
            color: #15803d;
            font-weight: 600;
        }

        .status-warning {
            color: #b45309;
            font-weight: 600;
        }

        .status-danger {
            color: #b91c1c;
            font-weight: 600;
        }

        div[data-testid="stMetric"] {
            background-color: white;
            color: #1e293b;
            padding: 15px;
            border-radius: 10px;
            border: 1px solid #e2e8f0;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
