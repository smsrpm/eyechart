from pathlib import Path

import streamlit as st

app_dir = Path(__file__).parent
st.set_page_config(
    page_title="Eye Chart",
    page_icon=str(app_dir / "static" / "eye-chart-icon.png"),
    layout="wide",
)
st.html(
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
)
st.iframe(app_dir / "docs" / "index.html", height=850, alt="Interactive eye chart")
