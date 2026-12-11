import streamlit as st
import plotly.graph_objects as go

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

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
        background-color: #f4f6f9;
    }

    /* Moldura mobile no desktop e tela cheia no celular */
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

    /* Esconder elementos extras padrão do Streamlit para visual mais limpo */
    #MainMenu, footer, header {visibility: hidden;}

    .splash-box {
        background: linear-gradient(160deg, #0f172a 0%, #1e293b 100%);
        color: #ffffff;
        border-radius: 24px;
        padding: 44px 24px;
        text-align: center;
        margin-top: 24px;
        margin-bottom: 20px;
        box-shadow: 0 12px 30px rgba(15, 23, 42, 0.18);
    }

    .splash-badge {
        display: inline-block;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #34d399;
        background: rgba(52, 211, 153, 0.12);
        padding: 5px 12px;
        border-radius: 999px;
        margin-bottom: 16px;
    }

    .splash-title {
        font-size: 32px;
        font-weight: 800;
        letter-spacing: -0.02em;
        margin: 0 0 8px 0;
    }

    .splash-sub {
        font-size: 14px;
        color: #cbd5e1;
        line-height: 1.5;
        margin: 0;
    }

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

    /* Botão discreto de detalhes colado na base do card */
    div[data-testid="stButton"] > button {
        width: 100%;
        border-radius: 0 0 14px 14px;
        border: 1px solid #e6e8ec;
        border-top: 1px solid #f1f5f9;
        background-color: #f8fafc;
        color: #334155;
        font-size: 11px;
        font-weight: 600;
        padding: 0.25rem 0.5rem;
        margin-bottom: 10px;
    }

    div[data-testid="stButton"] > button:hover {
        background-color: #eef2f6;
        color: #0f172a;
        border-color: #cbd5e1;
    }

    .detail-box {
        background: #ffffff;
        border: 1px solid #cbd5e1;
        border-radius: 18px;
        padding: 16px;
        margin-bottom: 14px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
    }

    .metric-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 8px;
        margin-top: 10px;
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

# 10 índices prioritários na tela principal
INDICATORS = [
    {
        "name": "Ibovespa",
        "code": "IBOV",
        "category": "Brasil",
        "price": "128.450 pts",
        "change": "+0,85%",
        "positive": True,
        "open": "127.365 pts",
        "high": "128.790 pts",
        "low": "127.120 pts",
        "series": [127365, 127600, 127480, 128100, 128320, 128450],
    },
    {
        "name": "Dólar Comercial",
        "code": "USD/BRL",
        "category": "Câmbio",
        "price": "R$ 5,78",
        "change": "+0,31%",
        "positive": True,
        "open": "R$ 5,76",
        "high": "R$ 5,80",
        "low": "R$ 5,74",
        "series": [5.76, 5.75, 5.74, 5.77, 5.79, 5.78],
    },
    {
        "name": "Euro",
        "code": "EUR/BRL",
        "category": "Câmbio",
        "price": "R$ 6,12",
        "change": "-0,19%",
        "positive": False,
        "open": "R$ 6,13",
        "high": "R$ 6,15",
        "low": "R$ 6,10",
        "series": [6.13, 6.15, 6.14, 6.11, 6.13, 6.12],
    },
    {
        "name": "S&P 500",
        "code": "SPX",
        "category": "EUA",
        "price": "5.940 pts",
        "change": "+0,52%",
        "positive": True,
        "open": "5.909 pts",
        "high": "5.952 pts",
        "low": "5.901 pts",
        "series": [5909, 5918, 5912, 5930, 5936, 5940],
    },
    {
        "name": "Nasdaq 100",
        "code": "NDX",
        "category": "EUA",
        "price": "20.890 pts",
        "change": "+0,74%",
        "positive": True,
        "open": "20.736 pts",
        "high": "20.940 pts",
        "low": "20.710 pts",
        "series": [20736, 20780, 20760, 20830, 20875, 20890],
    },
    {
        "name": "Ouro",
        "code": "XAU/USD",
        "category": "Commodities",
        "price": "US$ 2.745,80",
        "change": "+0,64%",
        "positive": True,
        "open": "US$ 2.728,30",
        "high": "US$ 2.752,00",
        "low": "US$ 2.724,10",
        "series": [2728.3, 2734.0, 2731.5, 2741.0, 2743.2, 2745.8],
    },
    {
        "name": "Minério de Ferro",
        "code": "FEF / CFR 62%",
        "category": "Commodities",
        "price": "US$ 104,50",
        "change": "-0,48%",
        "positive": False,
        "open": "US$ 105,00",
        "high": "US$ 105,40",
        "low": "US$ 104,10",
        "series": [105.0, 105.3, 104.8, 104.2, 104.6, 104.5],
    },
    {
        "name": "Brent Futuro",
        "code": "BZ / BRN",
        "category": "Commodities",
        "price": "US$ 73,40",
        "change": "+1,12%",
        "positive": True,
        "open": "US$ 72,59",
        "high": "US$ 73,85",
        "low": "US$ 72,40",
        "series": [72.59, 72.80, 72.65, 73.10, 73.50, 73.40],
    },
    {
        "name": "DI Futuro",
        "code": "DI1F27",
        "category": "Juros BR",
        "price": "12,42% a.a.",
        "change": "-0,06%",
        "positive": False,
        "open": "12,48% a.a.",
        "high": "12,50% a.a.",
        "low": "12,39% a.a.",
        "series": [12.48, 12.47, 12.49, 12.44, 12.43, 12.42],
    },
    {
        "name": "Bitcoin",
        "code": "BTC/USD",
        "category": "Cripto",
        "price": "US$ 96.420",
        "change": "+2,15%",
        "positive": True,
        "open": "US$ 94.390",
        "high": "US$ 97.100",
        "low": "US$ 94.150",
        "series": [94390, 94900, 95200, 95800, 96150, 96420],
    },
]


def build_sparkline(series: list[float], positive: bool, height: int = 56) -> go.Figure:
    cor_linha = "#059669" if positive else "#dc2626"
    cor_area = "rgba(5, 150, 105, 0.12)" if positive else "rgba(220, 38, 38, 0.12)"

    fig = go.Figure(
        go.Scatter(
            y=series,
            mode="lines",
            line=dict(color=cor_linha, width=2.2),
            fill="tozeroy" if False else "none",
            fillcolor=cor_area,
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


# --- TELA 1: ABERTURA ---
if st.session_state.show_splash:
    st.markdown(
        """
        <div class="splash-box">
            <div class="splash-badge">Mercado em Mosaico</div>
            <h1 class="splash-title">INdexor</h1>
            <p class="splash-sub">
                Os principais índices, câmbio e commodities em uma leitura rápida e limpa no celular.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Abrir mosaico", key="enter_app"):
        st.session_state.show_splash = False
        st.rerun()

# --- TELA 2: PRINCIPAL (MOSAICO DE 10 ÍNDICES + DETALHE AO CLICAR) ---
else:
    st.markdown(
        """
        <div class="app-topbar">
            <span class="app-brand">INdexor</span>
            <span class="app-pill">10 principais • Hoje</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Painel de detalhe quando o usuário clica em um índice
    if st.session_state.selected_code:
        item_detalhe = next(
            (x for x in INDICATORS if x["code"] == st.session_state.selected_code),
            None,
        )
        if item_detalhe:
            classe_delta = "delta-pos" if item_detalhe["positive"] else "delta-neg"
            st.markdown(
                f"""
                <div class="detail-box">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <strong style="font-size:16px; color:#0f172a;">{item_detalhe["name"]} ({item_detalhe["code"]})</strong>
                        <span style="font-size:11px; color:#64748b; font-weight:600;">{item_detalhe["category"]}</span>
                    </div>
                    <div style="font-size:24px; font-weight:800; color:#0f172a; margin-top:6px;">
                        {item_detalhe["price"]}
                        <span class="{classe_delta}" style="margin-left:8px;">{item_detalhe["change"]}</span>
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
            st.plotly_chart(
                build_sparkline(item_detalhe["series"], item_detalhe["positive"], height=130),
                use_container_width=True,
                config={"displayModeBar": False},
            )
            if st.button("Fechar detalhes", key="close_detail"):
                st.session_state.selected_code = None
                st.rerun()

    # Grade de 2 colunas com os 10 índices prioritários
    cols = st.columns(2, gap="small")
    for idx, item in enumerate(INDICATORS):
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
                build_sparkline(item["series"], item["positive"], height=54),
                use_container_width=True,
                config={"displayModeBar": False},
            )

            st.markdown("</div>", unsafe_allow_html=True)

            if st.button("Detalhes", key=f"btn_{item['code']}"):
                st.session_state.selected_code = item["code"]
                st.rerun()
