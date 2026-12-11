import streamlit as st
import plotly.graph_objects as go
import yfinance as yf

st.set_page_config(
    page_title="INdexor",
    page_icon="📊",
    layout="centered",
    initial_sidebar_state="collapsed",
)

if "show_splash" not in st.session_state:
    st.session_state.show_splash = True

if "selected_code" not in st.session_state:
    st.session_state.selected_code = None

if "range_selector" not in st.session_state:
    st.session_state.range_selector = "5A"

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .block-container {
        max-width: 430px !important;
        padding-top: 2.8rem !important;
        padding-bottom: 2.5rem !important;
        padding-left: 0.9rem !important;
        padding-right: 0.9rem !important;
    }

    .splash-wrapper {
        min-height: 72vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }

    .splash-box {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 20px;
        padding: 32px 18px;
        text-align: center;
        margin-bottom: 14px;
    }

    .splash-title {
        font-size: 46px;
        font-weight: 800;
        color: #64748b;
        margin: 0 0 18px 0;
        line-height: 1.1;
    }

    .splash-title span {
        color: #0f172a;
    }

    .gray-bars {
        display: flex;
        align-items: flex-end;
        justify-content: center;
        gap: 6px;
        height: 78px;
        margin-bottom: 12px;
    }

    .gray-bar {
        width: 12px;
        border-radius: 5px 5px 2px 2px;
        background: #94a3b8;
        animation: climb 0.6s ease-out both, drift 1.3s ease-in-out 0.6s infinite alternate;
    }

    .gray-bar:nth-child(1) { height: 25%; }
    .gray-bar:nth-child(2) { height: 38%; }
    .gray-bar:nth-child(3) { height: 50%; }
    .gray-bar:nth-child(4) { height: 64%; }
    .gray-bar:nth-child(5) { height: 78%; }
    .gray-bar:nth-child(6) { height: 95%; }

    @keyframes climb {
        from { transform: scaleY(0.1); opacity: 0.4; }
        to { transform: scaleY(1); opacity: 1; }
    }

    @keyframes drift {
        from { transform: scaleY(0.92); }
        to { transform: scaleY(1.06); }
    }

    .mosaic-header {
        font-size: 28px;
        font-weight: 800;
        color: #64748b;
        line-height: 1.2;
        margin: 0 0 12px 0;
        padding-top: 4px;
    }

    .mosaic-header span {
        color: #0f172a;
    }
