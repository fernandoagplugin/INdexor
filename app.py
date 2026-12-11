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

    .tile-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 10px;
        margin-bottom: 6px;
    }

    .tile-name {
        font-size: 13px;
        font-weight: 700;
        color: #0f172a;
    }

    .tile-price {
        font-size: 15px;
        font-weight: 800;
        color: #0f172a;
        margin: 2px 0;
    }

    .pos { color: #059669; font-size: 12px; font-weight: 700; }
    .neg { color: #dc2626; font-size: 12px; font-weight: 700; }
    </style>
    """,
    unsafe_allow_html=True,
)

INDICATOR_CONFIG = [
    {"name": "Ibovespa", "code": "IBOV", "ticker": "^BVSP", "fmt": "pts"},
    {"name": "Dólar Comercial", "code": "USD/BRL", "ticker": "BRL=X", "fmt": "brl"},
    {"name": "Euro", "code": "EUR/BRL", "ticker": "EURBRL=X", "fmt": "brl"},
    {"name": "S&P 500", "code": "SPX", "ticker": "^GSPC", "fmt": "pts"},
    {"name": "Nasdaq 100", "code": "NDX", "ticker": "^NDX", "fmt": "pts"},
    {"name": "Ouro", "code": "XAU/USD", "ticker": "GC=F", "fmt": "usd"},
    {"name": "Minério de Ferro", "code": "FEF / CFR 62%", "ticker": "TIO=F", "fmt": "usd"},
    {"name": "Brent Futuro", "code": "BZ / BRN", "ticker": "BZ=F", "fmt": "usd"},
    {"name": "DI Futuro", "code": "DI1", "ticker": "^IRX", "fmt": "pct"},
    {"name": "Bitcoin", "code": "BTC/USD", "ticker": "BTC-USD", "fmt": "usd_int"},
]

PLOTLY_STATIC_CONFIG = {
    "displayModeBar": False,
    "scrollZoom": False,
    "doubleClick": False,
}


def format_value(val: float, fmt: str)
