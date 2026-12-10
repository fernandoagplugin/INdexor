# INdexor

Painel móvel e visual em formato de mosaico para acompanhar os principais índices de mercado, câmbio e commodities em uma leitura limpa e rápida.

## Principais indicadores previstos
- **Brasil:** Ibovespa (`IBOV`), Dólar Comercial (`USD/BRL`), Euro (`EUR/BRL`), DI Futuro, Selic/CDI, IFIX, IDIV, IMAB, IRF-M.
- **Internacional:** S&P 500, Nasdaq, Ouro (`XAU/USD`), Minério de Ferro (`FEF / CFR 62%`), Brent Futuro (`BZ`), WTI Futuro (`CL`), Soja, Bitcoin (`BTC/USD`).

## Como executar localmente
```bash
git clone [https://github.com/fernandoagplugin/INdexor.git](https://github.com/fernandoagplugin/INdexor.git)
cd INdexor
pip install -r requirements.txt
streamlit run app.py
