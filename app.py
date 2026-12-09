from pathlib import Path

import streamlit as st

app_dir = Path(__file__).parent
st.set_page_config(
    page_title="Eye Chart",
    page_icon=str(app_dir / "eye-chart-icon.png"),
    layout="wide",
)
st.markdown(
    """
    <style>
    [data-testid="stHeader"], [data-testid="stToolbar"] { display: none; }
    [data-testid="stMainBlockContainer"] { padding: 0; max-width: none; }
    [data-testid="stVerticalBlock"] { gap: 0; }
    .stApp { background: #f1f0e9; }
    iframe[title="Interactive eye chart"] {
        display: block;
        height: 100vh !important;
        height: 100dvh !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)
st.iframe(app_dir / "chart.html", height=850, alt="Interactive eye chart")
