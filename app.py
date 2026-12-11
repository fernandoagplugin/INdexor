import datetime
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

if "show_all_catalog" not in st.session_state:
    st.session_state.show_all_catalog = False

if "last_refresh" not in st.session_state:
    st.session_state.last_refresh = datetime.datetime.now().strftime("%H:%M:%S")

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
        margin: 0 0 10px 0;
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

FULL_CATALOG = [
    {"name": "Ibovespa", "code": "IBOV", "ticker": "^BVSP", "fmt": "pts", "featured": True},
    {"name": "Dólar Comercial", "code": "USD/BRL", "ticker": "BRL=X", "fmt": "brl", "featured": True},
    {"name": "Euro", "code": "EUR/BRL", "ticker": "EURBRL=X", "fmt": "brl", "featured": True},
    {"name": "S&P 500", "code": "SPX", "ticker": "^GSPC", "fmt": "pts", "featured": True},
    {"name": "Nasdaq 100", "code": "NDX", "ticker": "^NDX", "fmt": "pts", "featured": True},
    {"name": "Ouro", "code": "XAU/USD", "ticker": "GC=F", "fmt": "usd", "featured": True},
    {"name": "Minério de Ferro", "code": "FEF / CFR 62%", "ticker": "TIO=F", "fmt": "usd", "featured": True},
    {"name": "Brent Futuro", "code": "BZ / BRN", "ticker": "BZ=F", "fmt": "usd", "featured": True},
    {"name": "DI Futuro", "code": "DI1", "ticker": "^IRX", "fmt": "pct", "featured": True},
    {"name": "Bitcoin", "code": "BTC/USD", "ticker": "BTC-USD", "fmt": "usd_int", "featured": True},
    # Catálogo expandido (exibido na busca ou ao ativar "Todos")
    {"name": "IFIX", "code": "IFIX", "ticker": "^IFIX", "fmt": "pts", "featured": False},
    {"name": "Small Cap", "code": "SMLL", "ticker": "^SMLL", "fmt": "pts", "featured": False},
    {"name": "Petróleo WTI", "code": "WTI", "ticker": "CL=F", "fmt": "usd", "featured": False},
    {"name": "Prata", "code": "XAG/USD", "ticker": "SI=F", "fmt": "usd", "featured": False},
    {"name": "Ethereum", "code": "ETH/USD", "ticker": "ETH-USD", "fmt": "usd_int", "featured": False},
    {"name": "Índice Dólar (DXY)", "code": "DXY", "ticker": "DX-Y.NYB", "fmt": "pts", "featured": False},
    {"name": "VIX (Volatilidade)", "code": "VIX", "ticker": "^VIX", "fmt": "pts", "featured": False},
    {"name": "Libra Esterlina", "code": "GBP/BRL", "ticker": "GBPBRL=X", "fmt": "brl", "featured": False},
]

PLOTLY_STATIC_CONFIG = {
    "displayModeBar": False,
    "scrollZoom": False,
    "doubleClick": False,
}


def format_value(val: float, fmt: str) -> str:
    if fmt == "brl":
        return f"R$ {val:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    if fmt == "usd":
        return f"US$ {val:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    if fmt == "usd_int":
        return f"US$ {val:,.0f}".replace(",", ".")
    if fmt == "pct":
        return f"{val:.2f}%".replace(".", ",")
    return f"{val:,.0f} pts".replace(",", ".")


def filter_catalog(items: list[dict], query: str, show_all: bool) -> list[dict]:
    q = (query or "").strip().lower()
    if q:
        return [
            x
            for x in items
            if q in x["name"].lower()
            or q in x["code"].lower()
            or q in x["ticker"].lower()
        ]
    if show_all:
        return items
    return [x for x in items if x.get("featured")]


@st.cache_data(ttl=45, show_spinner="Atualizando cotações...")
def fetch_live_indicators() -> list[dict]:
    results = []
    for cfg in FULL_CATALOG:
        price_val = None
        open_val = None
        high_val = None
        low_val = None
        pct_change = 0.0
        day_series = []

        try:
            hist = yf.download(
                cfg["ticker"],
                period="1d",
                interval="15m",
                progress=False,
                timeout=5,
            )
            if hist is None or hist.empty:
                hist = yf.download(
                    cfg["ticker"],
                    period="5d",
                    interval="1d",
                    progress=False,
                    timeout=5,
                )

            if hist is not None and not hist.empty:
                close_col = hist["Close"]
                if hasattr(close_col, "iloc") and getattr(close_col, "ndim", 1) > 1:
                    close_col = close_col.iloc[:, 0]
                closes = [float(x) for x in close_col.dropna().tolist()]

                if closes:
                    price_val = closes[-1]
                    day_series = closes
                    first_val = closes[0]
                    if first_val and first_val != 0:
                        pct_change = ((price_val - first_val) / first_val) * 100.0

                for col_name, target in [("Open", "open"), ("High", "high"), ("Low", "low")]:
                    if col_name in hist.columns:
                        s = hist[col_name]
                        if getattr(s, "ndim", 1) > 1:
                            s = s.iloc[:, 0]
                        clean = s.dropna()
                        if not clean.empty:
                            val = float(
                                clean.iloc[0]
                                if target == "open"
                                else (clean.max() if target == "high" else clean.min())
                            )
                            if target == "open":
                                open_val = val
                            elif target == "high":
                                high_val = val
                            else:
                                low_val = val
        except Exception:
            price_val = None

        if price_val is None:
            results.append(
                {
                    **cfg,
                    "price": "—",
                    "change": "0,00%",
                    "positive": True,
                    "open": "—",
                    "high": "—",
                    "low": "—",
                    "day_series": [],
                }
            )
            continue

        sinal = "+" if pct_change >= 0 else ""
        results.append(
            {
                **cfg,
                "price": format_value(price_val, cfg["fmt"]),
                "change": f"{sinal}{pct_change:.2f}%".replace(".", ","),
                "positive": pct_change >= 0,
                "open": format_value(open_val, cfg["fmt"]) if open_val is not None else "—",
                "high": format_value(high_val, cfg["fmt"]) if high_val is not None else "—",
                "low":
