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

if "detail_range" not in st.session_state:
    st.session_state.detail_range = "5A"

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
        background-color: #f4f6f9;
    }

    .block-container {
        max-width: 430px !important;
        padding-top: 1.2rem !important;
        padding-bottom: 2.5rem !important;
        padding-left: 0.9rem !important;
        padding-right: 0.9rem !important;
        margin: 0 auto !important;
    }

    @media (min-width: 640px) {
        .block-container {
            margin-top: 1.2rem !important;
            margin-bottom: 1.2rem !important;
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 32px;
            box-shadow: 0 20px 50px rgba(15, 23, 42, 0.10);
            padding: 1.4rem 1rem 2rem 1rem !important;
        }
    }

    #MainMenu, footer, header {visibility: hidden;}

    /* --- ABERTURA: NOME IMEDIATO + GRÁFICO CINZA CRESCENTE RÁPIDO --- */
    .splash-box {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 24px;
        padding: 32px 20px 26px 20px;
        text-align: center;
        margin-top: 14px;
        margin-bottom: 14px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
    }

    .splash-title {
        font-size: 48px;
        font-weight: 800;
        letter-spacing: -0.03em;
        color: #64748b;
        margin: 0 0 18px 0;
        line-height: 1.05;
    }

    .splash-title .in-bold {
        color: #0f172a;
    }

    .gray-bars {
        display: flex;
        align-items: flex-end;
        justify-content: center;
        gap: 7px;
        height: 88px;
        margin-bottom: 16px;
    }

    .gray-bar {
        width: 14px;
        border-radius: 6px 6px 2px 2px;
        background: linear-gradient(180deg, #475569 0%, #cbd5e1 100%);
        transform-origin: bottom;
        animation:
            fastClimb 0.65s cubic-bezier(0.22, 1, 0.36, 1) both,
            liveDrift 1.4s ease-in-out 0.65s infinite alternate;
    }

    .gray-bar:nth-child(1) { height: 22%; animation-delay: 0.00s, 0.65s; }
    .gray-bar:nth-child(2) { height: 32%; animation-delay: 0.04s, 0.75s; }
    .gray-bar:nth-child(3) { height: 42%; animation-delay: 0.08s, 0.85s; }
    .gray-bar:nth-child(4) { height: 54%; animation-delay: 0.12s, 0.95s; }
    .gray-bar:nth-child(5) { height: 65%; animation-delay: 0.16s, 1.05s; }
    .gray-bar:nth-child(6) { height: 76%; animation-delay: 0.20s, 1.15s; }
    .gray-bar:nth-child(7) { height: 88%; animation-delay: 0.24s, 1.25s; }
    .gray-bar:nth-child(8) { height: 100%; animation-delay: 0.28s, 1.35s; }

    @keyframes fastClimb {
        0% {
            transform: scaleY(0.08);
            opacity: 0.35;
        }
        100% {
            transform: scaleY(1);
            opacity: 1;
        }
    }

    @keyframes liveDrift {
        0% {
            transform: scaleY(0.92);
        }
        100% {
            transform: scaleY(1.06);
        }
    }

    .splash-sub {
        font-size: 13px;
        color: #64748b;
        margin-top: 4px;
    }

    /* --- MOSAICO E DETALHES --- */
    .app-topbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 12px;
        padding: 2px 4px;
    }

    .app-brand {
        font-size: 21px;
        font-weight: 800;
        color: #0f172a;
        letter-spacing: -0.02em;
    }

    .app-pill {
        font-size: 11px;
        font-weight: 600;
        color: #475569;
        background: #e2e8f0;
        padding: 4px 10px;
        border-radius: 999px;
    }

    .tile-card {
        background: #ffffff;
        border: 1px solid #e6e8ec;
        border-bottom: none;
        border-radius: 16px 16px 0 0;
        padding: 12px 12px 4px 12px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }

    .tile-chart-wrap {
        background: #ffffff;
        border-left: 1px solid #e6e8ec;
        border-right: 1px solid #e6e8ec;
        padding: 0 6px;
    }

    .tile-title {
        font-size: 13px;
        font-weight: 700;
        color: #0f172a;
        line-height: 1.25;
        margin-bottom: 4px;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    .tile-price {
        font-size: 16px;
        font-weight: 800;
        color: #0f172a;
        line-height: 1.2;
        margin-bottom: 2px;
    }

    .delta-pos {
        color: #059669;
        font-size: 12px;
        font-weight: 700;
    }

    .delta-neg {
        color: #dc2626;
        font-size: 12px;
        font-weight: 700;
    }

    div[data-testid="stButton"] > button {
        width: 100%;
        border-radius: 12px;
        border: 1px solid #cbd5e1;
        background-color: #ffffff;
        color: #0f172a;
        font-size: 12px;
        font-weight: 700;
        padding: 0.45rem 0.6rem;
        margin-bottom: 10px;
    }

    .card-btn div[data-testid="stButton"] > button {
        border-radius: 0 0 14px 14px;
        border: 1px solid #e6e8ec;
        border-top: 1px solid #f1f5f9;
        background-color: #f8fafc;
        color: #334155;
        font-size: 11px;
        font-weight: 600;
        padding: 0.25rem 0.5rem;
    }

    .detail-box {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 18px;
        padding: 16px;
        margin-bottom: 12px;
    }

    .metric-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 8px;
        margin-top: 12px;
    }

    .metric-mini {
        background: #f8fafc;
        border-radius: 10px;
        padding: 8px;
        text-align: center;
    }

    .metric-mini span {
        display: block;
        font-size: 10px;
        color: #64748b;
        font-weight: 600;
    }

    .metric-mini strong {
        font-size: 12px;
        color: #0f172a;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

INDICATOR_CONFIG = [
    {"name": "Ibovespa", "code": "IBOV", "ticker": "^BVSP", "category": "Brasil", "fmt": "pts"},
    {"name": "Dólar Comercial", "code": "USD/BRL", "ticker": "BRL=X", "category": "Câmbio", "fmt": "brl"},
    {"name": "Euro", "code": "EUR/BRL", "ticker": "EURBRL=X", "category": "Câmbio", "fmt": "brl"},
    {"name": "S&P 500", "code": "SPX", "ticker": "^GSPC", "category": "EUA", "fmt": "pts"},
    {"name": "Nasdaq 100", "code": "NDX", "ticker": "^NDX", "category": "EUA", "fmt": "pts"},
    {"name": "Ouro", "code": "XAU/USD", "ticker": "GC=F", "category": "Commodities", "fmt": "usd"},
    {"name": "Minério de Ferro", "code": "FEF / CFR 62%", "ticker": "TIO=F", "category": "Commodities", "fmt": "usd"},
    {"name": "Brent Futuro", "code": "BZ / BRN", "ticker": "BZ=F", "category": "Commodities", "fmt": "usd"},
    {"name": "DI Futuro", "code": "DI1", "ticker": "^IRX", "category": "Juros", "fmt": "pct"},
    {"name": "Bitcoin", "code": "BTC/USD", "ticker": "BTC-USD", "category": "Cripto", "fmt": "usd_int"},
]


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


@st.cache_data(ttl=120, show_spinner=False)
def fetch_live_indicators() -> list[dict]:
    results = []
    for cfg in INDICATOR_CONFIG:
        ticker = cfg["ticker"]
        fmt = cfg["fmt"]
        price_val = None
        open_val = None
        high_val = None
        low_val = None
        pct_change = 0.0
        day_series = []

        try:
            tk = yf.Ticker(ticker)
            hist = tk.history(period="1d", interval="15m", timeout=6)

            if hist is None or hist.empty:
                hist = tk.history(period="5d", interval="1d", timeout=6)

            if hist is not None and not hist.empty:
                closes = hist["Close"].dropna().tolist()
                if closes:
                    price_val = float(closes[-1])
                    day_series = [float(x) for x in closes]

                open_val = (
                    float(hist["Open"].dropna().iloc[0])
                    if "Open" in hist and not hist["Open"].dropna().empty
                    else price_val
                )
                high_val = (
                    float(hist["High"].dropna().max())
                    if "High" in hist and not hist["High"].dropna().empty
                    else price_val
                )
                low_val = (
                    float(hist["Low"].dropna().min())
                    if "Low" in hist and not hist["Low"].dropna().empty
                    else price_val
                )

                try:
                    info = tk.fast_info
                    prev_close = getattr(info, "previous_close", None)
                except Exception:
                    prev_close = None

                if prev_close and prev_close > 0:
                    pct_change = ((price_val - float(prev_close)) / float(prev_close)) * 100.0
                elif open_val and open_val > 0:
                    pct_change = ((price_val - open_val) / open_val) * 100.0
        except Exception:
            price_val = None

        if price_val is None:
            results.append(
                {
                    **cfg,
                    "price": "Sem dado",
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
        change_str = f"{sinal}{pct_change:.2f}%".replace(".", ",")

        results.append(
            {
                **cfg,
                "price": format_value(price_val, fmt),
                "change": change_str,
                "positive": pct_change >= 0,
                "open": format_value(open_val, fmt) if open_val is not None else "—",
                "high": format_value(high_val, fmt) if high_val is not None else "—",
                "low": format_value(low_val, fmt) if low_val is not None else "—",
                "day_series": day_series,
            }
        )
    return results


@st.cache_data(ttl=900, show_spinner=False)
def fetch_historical_series(ticker: str, period: str = "5y") -> tuple[list, list[float]]:
    try:
        tk = yf.Ticker(ticker)
        hist = tk.history(
            period=period,
            interval="1wk" if period in ("5y", "max") else "1d",
            timeout=8,
        )
        if hist is None or hist.empty:
            hist = tk.history(period="5y", interval="1mo", timeout=8)
        if hist is not None and not hist.empty:
            s = hist["Close"].dropna()
            dates = [idx.strftime("%d/%m/%Y") for idx in s.index]
            vals = [float(v) for v in s.tolist()]
            return dates, vals
    except Exception:
        pass
    return [], []


def build_day_sparkline(series: list[float], positive: bool, height: int = 54) -> go.Figure:
    cor_linha = "#059669" if positive else "#dc2626"
    fig = go.Figure(
        go.Scatter(
            y=series if series else [0, 1],
            mode="lines",
            line=dict(color=cor_linha, width=2.2),
            hovertemplate="%{y}<extra></extra>",
        )
    )
    fig.update_layout(
        height=height,
        margin=dict(l=2, r=2, t=2, b=2),
        xaxis=dict(visible=False, fixedrange=True),
        yaxis=dict(visible=False, fixedrange=True),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig


def build_google_style_chart(dates: list, vals: list[float], height: int = 230) -> go.Figure:
    if not vals:
        return build_day_sparkline([], True, height=height)

    start_val = vals[0]
    end_val = vals[-1]
    is_up = end_val >= start_val

    cor_linha = "#1a73e8" if is_up else "#d93025"
    cor_fill = "rgba(26, 115, 232, 0.12)" if is_up else "rgba(217, 48, 37, 0.12)"

    fig = go.Figure()

    fig.add_hline(
        y=start_val,
        line_dash="dot",
        line_color="#9aa0a6",
        line_width=1.3,
    )

    fig.add_trace(
        go.Scatter(
            x=dates if dates else list(range(len(vals))),
            y=vals,
            mode="lines",
            line=dict(color=cor_linha, width=2.2),
            fill="tozeroy",
            fillcolor=cor_fill,
            hovertemplate="%{x}<br><b>%{y:,.2f}</b><extra></extra>",
        )
    )

    fig.update_layout(
        height=height,
        margin=dict(l=4, r=4, t=12, b=16),
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            tickfont=dict(size=10, color="#5f6368"),
            nticks=4,
        ),
        yaxis=dict(
            side="right",
            showgrid=True,
            gridcolor="#eef0f2",
            zeroline=False,
            tickfont=dict(size=10, color="#5f6368"),
        ),
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        hovermode="x unified",
    )
    return fig


# --- TELA 1: ABERTURA ---
if st.session_state.show_splash:
    st.markdown(
        """
        <div class="splash-box">
            <h1 class="splash-title"><span class="in-bold">IN</span>dexor</h1>
            <div class="gray-bars">
                <div class="gray-bar"></div>
                <div class="gray-bar"></div>
                <div class="gray-bar"></div>
                <div class="gray-bar"></div>
                <div class="gray-bar"></div>
                <div class="gray-bar"></div>
                <div class="gray-bar"></div>
                <div class="gray-bar"></div>
            </div>
            <div class="splash-sub">Índices, câmbio e commodities em leitura rápida</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Entrar no mosaico", key="enter_app"):
        st.session_state.show_splash = False
        st.rerun()

# --- TELA 2A: DETALHE ---
elif st.session_state.selected_code:
    indicators = fetch_live_indicators()
    item_detalhe = next(
        (x for x in indicators if x["code"] == st.session_state.selected_code),
        None,
    )

    if st.button("← Voltar ao mosaico", key="back_to_mosaic"):
        st.session_state.selected_code = None
        st.rerun()

    if item_detalhe:
        classe_delta = "delta-pos" if item_detalhe["positive"] else "delta-neg"
        st.markdown(
            f"""
            <div class="detail-box">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <strong style="font-size:17px; color:#0f172a;">{item_detalhe["name"]}</strong>
                    <span style="font-size:11px; color:#64748b; font-weight:600;">{item_detalhe["code"]} • {item_detalhe["category"]}</span>
                </div>
                <div style="font-size:26px; font-weight:800; color:#0f172a; margin-top:6px;">
                    {item_detalhe["price"]}
                    <span class="{classe_delta}" style="margin-left:8px;">{item_detalhe["change"]} hoje</span>
                </div>
                <div class="metric-grid">
                    <div class="metric-mini"><span>Abertura</span><strong>{item_detalhe["open"]}</strong></div>
                    <div class="metric-mini"><span>Máxima</span><strong>{item_detalhe["high"]}</strong></div>
                    <div class="metric-mini"><span>Mínima</span><strong>{item_detalhe["low"]}</strong></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        periodo_map = {"1A": "1y", "5A": "5y", "MÁX": "max"}
        periodo_label = st.segmented_control(
            "Período histórico",
            options=["1A", "5A", "MÁX"],
            default=st.session_state.detail_range,
            key="range_selector",
        )
        if periodo_label:
            st.session_state.detail_range = periodo_label

        yf_period = periodo_map.get(st.session_state.detail_range, "5y")
        dates, vals = fetch_historical_series(item_detalhe["ticker"], period=yf_period)

        if vals:
            variacao_periodo = ((vals[-1] - vals[0]) / vals[0]) * 100.0 if vals[0] != 0 else 0.0
            sinal_p = "+" if variacao_periodo >= 0 else ""
            cor_p = "#1a73e8" if variacao_periodo >= 0 else "#d93025"
            st.markdown(
                f"""
                <div style="font-size:12px; color:#5f6368; margin:4px 0 6px 2px;">
                    Variação em {st.session_state.detail_range}:
                    <strong style="color:{cor_p};">{sinal_p}{variacao_periodo:.2f}%</strong>
                </div>
                """.replace(".", ","),
                unsafe_allow_html=True,
            )

        st.plotly_chart(
            build_google_style_chart(dates, vals, height=235),
            use_container_width=True,
            config={"displayModeBar": False},
        )

        if st.button("← Voltar ao mosaico", key="back_to_mosaic_bottom"):
            st.session_state.selected_code = None
            st.rerun()

# --- TELA 2B: PRINCIPAL (MOSAICO DE 10 ÍNDICES) ---
else:
    indicators = fetch_live_indicators()

    st.markdown(
        """
        <div class="app-topbar">
            <span class="app-brand"><span style="color:#0f172a;">IN</span><span style="color:#64748b;">dexor</span></span>
            <span class="app-pill">10 principais • Dia</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(2, gap="small")
    for idx, item in enumerate(indicators):
        with cols[idx % 2]:
            classe_delta = "delta-pos" if item["positive"] else "delta-neg"
            seta = "▲" if item["positive"] else "▼"

            st.markdown(
                f"""
                <div class="tile-card">
                    <div class="tile-title">{item["name"]}</div>
                    <div class="tile-price">{item["price"]}</div>
                    <div class="{classe_delta}">{seta} {item["change"]}</div>
                </div>
                <div class="tile-chart-wrap">
                """,
                unsafe_allow_html=True,
            )

            st.plotly_chart(
                build_day_sparkline(item["day_series"], item["positive"], height=54),
                use_container_width=True,
                config={"displayModeBar": False},
            )

            st.markdown("</div><div class='card-btn'>", unsafe_allow_html=True)

            if st.button("Detalhes", key=f"btn_{item['code']}"):
                st.session_state.selected_code = item["code"]
                st.session_state.detail_range = "5A"
                st.rerun()

            st.markdown("</div>", unsafe_allow_html=True)
