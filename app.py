import datetime
from zoneinfo import ZoneInfo
import streamlit as st
import plotly.graph_objects as go
import yfinance as yf

TZ_SP = ZoneInfo("America/Sao_Paulo")


def now_sp_str() -> str:
    return datetime.datetime.now(TZ_SP).strftime("%H:%M:%S")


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
    st.session_state.last_refresh = now_sp_str()

if "sync_token" not in st.session_state:
    st.session_state.sync_token = 0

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


def _extract_latest_from_fast_info(ticker_symbol: str) -> tuple[float | None, float | None]:
    try:
        tk = yf.Ticker(ticker_symbol)
        fi = tk.fast_info
        last_p = getattr(fi, "last_price", None)
        prev_c = getattr(fi, "previous_close", None)
        last_val = float(last_p) if last_p is not None and float(last_p) > 0 else None
        prev_val = float(prev_c) if prev_c is not None and float(prev_c) > 0 else None
        return last_val, prev_val
    except Exception:
        return None, None


@st.cache_data(ttl=30, show_spinner="Atualizando cotações...")
def fetch_live_indicators(sync_token: int = 0) -> list[dict]:
    _ = sync_token
    results = []
    for cfg in FULL_CATALOG:
        price_val = None
        open_val = None
        high_val = None
        low_val = None
        pct_change = 0.0
        day_series = []

        fast_price, prev_close = _extract_latest_from_fast_info(cfg["ticker"])

        try:
            hist = yf.download(
                cfg["ticker"],
                period="2d",
                interval="15m",
                auto_adjust=True,
                progress=False,
                timeout=6,
            )
            if hist is None or hist.empty:
                hist = yf.download(
                    cfg["ticker"],
                    period="5d",
                    interval="1d",
                    auto_adjust=True,
                    progress=False,
                    timeout=6,
                )

            if hist is not None and not hist.empty:
                close_col = hist["Close"]
                if hasattr(close_col, "iloc") and getattr(close_col, "ndim", 1) > 1:
                    close_col = close_col.iloc[:, 0]
                closes = [float(x) for x in close_col.dropna().tolist()]

                if closes:
                    day_series = closes[-40:] if len(closes) > 40 else closes
                    price_val = fast_price if fast_price is not None else closes[-1]

                    ref_val = prev_close if prev_close is not None else closes[0]
                    if ref_val and ref_val != 0:
                        pct_change = ((price_val - ref_val) / ref_val) * 100.0

                for col_name, target in [("Open", "open"), ("High", "high"), ("Low", "low")]:
                    if col_name in hist.columns:
                        s = hist[col_name]
                        if getattr(s, "ndim", 1) > 1:
                            s = s.iloc[:, 0]
                        clean = s.dropna()
                        if not clean.empty:
                            val = float(
                                clean.iloc[-1]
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
            price_val = fast_price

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
                "low": format_value(low_val, cfg["fmt"]) if low_val is not None else "—",
                "day_series": day_series,
            }
        )
    return results


@st.cache_data(ttl=900, show_spinner=False)
def fetch_historical_series(ticker: str, period: str = "5y") -> tuple[list[str], list[float]]:
    interval_map = {"5d": "1h", "1mo": "1d", "1y": "1d", "5y": "1wk", "max": "1wk"}
    interval = interval_map.get(period, "1wk")
    date_fmt = "%d/%m %H:%M" if period == "5d" else "%d/%m/%Y"

    try:
        hist = yf.download(
            ticker,
            period=period,
            interval=interval,
            auto_adjust=True,
            progress=False,
            timeout=6,
        )
        if hist is not None and not hist.empty and "Close" in hist.columns:
            close_col = hist["Close"]
            if getattr(close_col, "ndim", 1) > 1:
                close_col = close_col.iloc[:, 0]
            s = close_col.dropna()
            dates = [idx.strftime(date_fmt) for idx in s.index]
            vals = [float(v) for v in s.tolist()]
            return dates, vals
    except Exception:
        pass
    return [], []


def build_day_chart(series: list[float], positive: bool, height: int = 48) -> go.Figure:
    cor = "#059669" if positive else "#dc2626"
    fig = go.Figure(
        go.Scatter(
            y=series if series else [0, 1],
            mode="lines",
            line=dict(color=cor, width=2),
            hoverinfo="skip",
        )
    )
    fig.update_layout(
        height=height,
        margin=dict(l=0, r=0, t=2, b=2),
        dragmode=False,
        xaxis=dict(visible=False, fixedrange=True),
        yaxis=dict(visible=False, fixedrange=True),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig


def build_google_chart(dates: list[str], vals: list[float], height: int = 230) -> go.Figure:
    fig = go.Figure()
    if vals:
        start_val = vals[0]
        is_up = vals[-1] >= start_val
        cor_linha = "#1a73e8" if is_up else "#d93025"
        cor_area = "rgba(26, 115, 232, 0.12)" if is_up else "rgba(217, 48, 37, 0.12)"

        fig.add_hline(y=start_val, line_dash="dot", line_color="#9aa0a6", line_width=1.2)
        fig.add_trace(
            go.Scatter(
                x=dates if dates else list(range(len(vals))),
                y=vals,
                mode="lines",
                line=dict(color=cor_linha, width=2.2),
                fill="tozeroy",
                fillcolor=cor_area,
                hovertemplate="%{x}<br><b>%{y:,.2f}</b><extra></extra>",
            )
        )

    fig.update_layout(
        height=height,
        margin=dict(l=4, r=4, t=10, b=14),
        dragmode=False,
        xaxis=dict(
            showgrid=False,
            fixedrange=True,
            tickfont=dict(size=10, color="#5f6368"),
            nticks=4,
        ),
        yaxis=dict(
            side="right",
            showgrid=True,
            gridcolor="#eef0f2",
            fixedrange=True,
            tickfont=dict(size=10, color="#5f6368"),
        ),
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        hovermode="x unified",
    )
    return fig


if st.session_state.show_splash:
    st.markdown(
        """
        <div class="splash-wrapper">
            <div class="splash-box">
                <h1 class="splash-title"><span>IN</span>dexor</h1>
                <div class="gray-bars">
                    <div class="gray-bar"></div>
                    <div class="gray-bar"></div>
                    <div class="gray-bar"></div>
                    <div class="gray-bar"></div>
                    <div class="gray-bar"></div>
                    <div class="gray-bar"></div>
                </div>
                <div style="font-size:13px; color:#64748b;">Índices, câmbio e commodities</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Entrar no mosaico", use_container_width=True):
        st.session_state.show_splash = False
        st.rerun()

elif st.session_state.selected_code:
    if st.button("← Voltar ao mosaico", use_container_width=True):
        st.session_state.selected_code = None
        st.rerun()

    indicators = fetch_live_indicators(st.session_state.sync_token)
    item = next((x for x in indicators if x["code"] == st.session_state.selected_code), None)

    if item:
        classe_var = "pos" if item["positive"] else "neg"
        st.markdown(
            f"""
            <div class="tile-card">
                <div class="tile-name">{item["name"]} ({item["code"]})</div>
                <div class="tile-price">{item["price"]} <span class="{classe_var}">{item["change"]}</span></div>
                <div style="font-size:12px; color:#64748b;">
                    Abertura: <b>{item["open"]}</b> • Máx: <b>{item["high"]}</b> • Mín: <b>{item["low"]}</b>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        periodo_map = {"1S": "5d", "1M": "1mo", "1A": "1y", "5A": "5y", "MÁX": "max"}
        escolha = st.segmented_control(
            "Período",
            options=["1S", "1M", "1A", "5A", "MÁX"],
            key="range_selector",
        )
        periodo_ativo = escolha or st.session_state.range_selector

        dates, vals = fetch_historical_series(
            item["ticker"],
            period=periodo_map.get(periodo_ativo, "5y"),
        )
        st.plotly_chart(
            build_google_chart(dates, vals),
            use_container_width=True,
            config=PLOTLY_STATIC_CONFIG,
        )

else:
    st.markdown('<div class="mosaic-header"><span>IN</span>dexor</div>', unsafe_allow_html=True)

    col_busca, col_acao = st.columns([3, 1], gap="small")
    with col_busca:
        busca = st.text_input(
            "Buscar índice",
            placeholder="Buscar índice, moeda ou ticker...",
            label_visibility="collapsed",
        )
    with col_acao:
        label_toggle = "Top 10" if st.session_state.show_all_catalog else "Todos"
        if st.button(label_toggle, key="toggle_all_catalog", use_container_width=True):
            st.session_state.show_all_catalog = not st.session_state.show_all_catalog
            st.rerun()

    col_status, col_refresh = st.columns([3, 1], gap="small")
    with col_status:
        st.caption(f"Atualizado às {st.session_state.last_refresh}")
    with col_refresh:
        if st.button("↻ Sync", key="force_sync", use_container_width=True):
            st.session_state.sync_token += 1
            fetch_live_indicators.clear()
            st.session_state.last_refresh = now_sp_str()
            st.rerun()

    all_indicators = fetch_live_indicators(st.session_state.sync_token)
    visible_indicators = filter_catalog(
        all_indicators,
        query=busca,
        show_all=st.session_state.show_all_catalog,
    )

    if not visible_indicators:
        st.info("Nenhum índice encontrado com esse termo na lista.")
    else:
        cols = st.columns(2, gap="small")
        for idx, item in enumerate(visible_indicators):
            with cols[idx % 2]:
                classe_var = "pos" if item["positive"] else "neg"
                seta = "▲" if item["positive"] else "▼"
                st.markdown(
                    f"""
                    <div class="tile-card">
                        <div class="tile-name">{item["name"]}</div>
                        <div class="tile-price">{item["price"]}</div>
                        <div class="{classe_var}">{seta} {item["change"]}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.plotly_chart(
                    build_day_chart(item["day_series"], item["positive"]),
                    use_container_width=True,
                    config=PLOTLY_STATIC_CONFIG,
                )
                if st.button("Detalhes", key=f"det_{item['code']}", use_container_width=True):
                    st.session_state.selected_code = item["code"]
                    st.session_state.range_selector = "5A"
                    st.rerun()
