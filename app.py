import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(
    page_title="INdexor",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .tile-card {
        background: #ffffff;
        border: 1px solid #e6e8ec;
        border-radius: 16px;
        padding: 16px;
        margin-bottom: 12px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }

    .tile-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 6px;
    }

    .tile-title {
        font-size: 15px;
        font-weight: 700;
        color: #0f172a;
    }

    .tile-code {
        font-size: 11px;
        font-weight: 600;
        color: #64748b;
        background: #f1f5f9;
        padding: 3px 8px;
        border-radius: 999px;
    }

    .tile-price {
        font-size: 22px;
        font-weight: 700;
        color: #0f172a;
        margin: 4px 0;
    }

    .delta-pos {
        color: #059669;
        font-size: 13px;
        font-weight: 600;
    }

    .delta-neg {
        color: #dc2626;
        font-size: 13px;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Dados iniciais de exemplo (prontos para conectar fontes reais depois)
INDICATORS = [
    {
        "name": "Ouro",
        "code": "XAU/USD",
        "category": "Commodities",
        "price": "US$ 2.745,80",
        "change": "+0,64%",
        "positive": True,
        "series": [2710, 2722, 2718, 2734, 2740, 2745.8],
    },
    {
        "name": "Minério de Ferro",
        "code": "FEF / CFR 62%",
        "category": "Commodities",
        "price": "US$ 104,50",
        "change": "-0,48%",
        "positive": False,
        "series": [106.2, 105.8, 106.0, 105.1, 104.9, 104.5],
    },
    {
        "name": "Dólar Comercial",
        "code": "USD/BRL",
        "category": "Câmbio",
        "price": "R$ 5,78",
        "change": "+0,31%",
        "positive": True,
        "series": [5.74, 5.75, 5.73, 5.76, 5.77, 5.78],
    },
    {
        "name": "Euro",
        "code": "EUR/BRL",
        "category": "Câmbio",
        "price": "R$ 6,12",
        "change": "-0,19%",
        "positive": False,
        "series": [6.15, 6.14, 6.16, 6.13, 6.13, 6.12],
    },
    {
        "name": "Brent Futuro",
        "code": "BZ / BRN",
        "category": "Commodities",
        "price": "US$ 73,40",
        "change": "+1,12%",
        "positive": True,
        "series": [71.9, 72.1, 72.4, 72.0, 72.9, 73.4],
    },
    {
        "name": "Ibovespa",
        "code": "IBOV",
        "category": "Índices",
        "price": "128.450 pts",
        "change": "+0,85%",
        "positive": True,
        "series": [126800, 127100, 127050, 127600, 128000, 128450],
    },
]

st.title("INdexor")
st.caption("Mosaico rápido de índices, câmbio e commodities • Prévia inicial")

categorias = ["Todos"] + sorted({item["category"] for item in INDICATORS})
filtro = st.segmented_control("Filtrar por categoria", categorias, default="Todos")

filtrados = (
    INDICATORS
    if filtro == "Todos"
    else [item for item in INDICATORS if item["category"] == filtro]
)

cols = st.columns(2)
for idx, item in enumerate(filtrados):
    with cols[idx % 2]:
        cor_linha = "#059669" if item["positive"] else "#dc2626"
        classe_delta = "delta-pos" if item["positive"] else "delta-neg"

        st.markdown(
            f"""
            <div class="tile-card">
                <div class="tile-header">
                    <span class="tile-title">{item["name"]}</span>
                    <span class="tile-code">{item["code"]}</span>
                </div>
                <div class="tile-price">{item["price"]}</div>
                <div class="{classe_delta}">{item["change"]} hoje</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        fig = go.Figure(
            go.Scatter(
                y=item["series"],
                mode="lines",
                line=dict(color=cor_linha, width=2.5),
                hoverinfo="y",
            )
        )
        fig.update_layout(
            height=90,
            margin=dict(l=0, r=0, t=4, b=4),
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
