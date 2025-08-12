import streamlit as st
import pandas as pd
import yfinance as yf
import datetime as dt
import numpy as np


@st.cache_data
def load_tickers_from_file(file_path: str) -> list[str]:
    base = pd.read_csv(file_path, sep=";", index_col=0)
    tickers = base.index.tolist()
    tickers = [str(item).strip() for item in tickers if pd.notna(item) and str(item).strip()]
    tickers = [item + ".SA" for item in tickers]
    print(f"Tickers loaded: {tickers}")
    return tickers


@st.cache_data
def load_quotes_from_tickers(tickers: list[str]):
    try:
        data = yf.Tickers(" ".join(tickers))
        quotes = data.history(period="15y")
        quotes = quotes["Close"]
        valid_columns = []
        for col in quotes.columns:
            if not quotes[col].isna().all():
                valid_columns.append(col)
        filtered_quotes = quotes[valid_columns]
        failed_count = len(tickers) - len(valid_columns)
        print(f"✅ {len(valid_columns)} stocks loaded successfully")
        if failed_count > 0:
            print(f"⚠️ {failed_count} stocks failed to load")
        return filtered_quotes
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return pd.DataFrame()


def fetch_text_color(val: float) -> str:
    if val > 0:
        return f":green[{val:.1%}]"
    elif val < 0:
        return f":red[{val:.1%}]"
    else:
        return f":gray[{val:.1%}]"


tickers_from_file = load_tickers_from_file("IBOV.csv")
quotes = load_quotes_from_tickers(tickers_from_file)

st.write(
    """
# StockPrice

Visualização de preços históricos de ações utilizando dados do Yahoo Finance dos últimos 15 anos.
"""
)

st.sidebar.header("Filtros")

default_stocks = []
popular_stocks = ["PETR4.SA", "VALE3.SA", "ITUB4.SA"]
for stock in popular_stocks:
    if stock in quotes.columns:
        default_stocks.append(stock)
        if len(default_stocks) == 3:
            break

selected_quotes = st.sidebar.multiselect(label="Selecione as ações para visualizar:", options=quotes.columns, placeholder="Ações disponíveis", default=default_stocks)
if selected_quotes:
    filtered_quotes = quotes[selected_quotes]
    if len(selected_quotes) == 1:
        single_quote = selected_quotes[0]
        filtered_quotes = filtered_quotes.rename(columns={single_quote: "Close"})
    min_date = filtered_quotes.index.min().to_pydatetime()
    max_date = filtered_quotes.index.max().to_pydatetime()
    date_interval = st.sidebar.slider("Selecione o intervalo de datas:", min_value=min_date, max_value=max_date, value=(min_date, max_date), step=dt.timedelta(days=1), format="DD/MM/YY")

    filtered_quotes = filtered_quotes.loc[date_interval[0] : date_interval[1]]

    st.line_chart(
        filtered_quotes,
    )

    wallet = [1000 for quote in selected_quotes]
    wallet_initial_value = sum(wallet)

    quotes_performance_text = ""
    for i, quote in enumerate(selected_quotes):
        try:
            quote_performance = filtered_quotes[quote].iloc[-1] / filtered_quotes[quote].iloc[0] - 1
            quote_performance = float(quote_performance)
            if pd.isna(quote_performance):
                quote_performance = 0.0
            wallet[i] = wallet[i] * (1 + quote_performance)
            quotes_performance_text += f"  \n- {quote}: {fetch_text_color(quote_performance)}"
        except:
            quote_performance = 0.0
            wallet[i] = wallet[i] * (1 + quote_performance)
            quotes_performance_text += f"  \n- {quote}: {fetch_text_color(0)}"

    wallet_final_value = sum(wallet)
    if wallet_initial_value > 0 and not pd.isna(wallet_final_value):
        wallet_performance = (wallet_final_value / wallet_initial_value) - 1
    else:
        wallet_performance = 0.0

    if pd.isna(wallet_performance):
        wallet_performance = 0.0
    wallet_performance_text = f"  {fetch_text_color(wallet_performance)}"

    st.write(
        f"""
    ### Performance dos ativos

    Performance de cada ativo no período selecionado, considerando o valor inicial como 100%:

    {quotes_performance_text}

    Performance da carteira com os ativos selecionados: {wallet_performance_text}
    """
    )
else:
    representative_stocks = []
    sectors = {"💼 Petróleo (PETR4)": "PETR4.SA", "🏦 Bancos (ITUB4)": "ITUB4.SA", "⚡ Tecnologia (WEGE3)": "WEGE3.SA"}
    placeholder_data = pd.DataFrame(index=quotes.index)

    for sector_name, ticker in sectors.items():
        if ticker in quotes.columns:
            placeholder_data[sector_name] = quotes[ticker]
            representative_stocks.append(ticker)

    if len(representative_stocks) < 2:
        available_stocks = list(quotes.columns)[:3]
        placeholder_data = pd.DataFrame()
        for i, stock in enumerate(available_stocks):
            sector_names = ["💼 Setor 1", "🏦 Setor 2", "⚡ Setor 3"]
            placeholder_data[f"{sector_names[i]} ({stock[:4]})"] = quotes[stock]

    st.line_chart(placeholder_data, height=400)

    st.info(
        """
    ##### 👆 **Selecione uma ou mais ações no painel lateral para começar.**

    💡 **Dica**: Comece com 2-5 ações para melhor visualização.

    📊 **Disponíveis**: **{} ações** carregadas com sucesso.
    """.format(
            len(quotes.columns)
        )
    )

    st.write("### 🔥 Ações mais populares:")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("**Grandes Bancos:**")
        if "ITUB4.SA" in quotes.columns:
            st.write("• ITUB4.SA (Itaú)")
        if "BBDC4.SA" in quotes.columns:
            st.write("• BBDC4.SA (Bradesco)")
    with col2:
        st.write("**Commodities:**")
        if "PETR4.SA" in quotes.columns:
            st.write("• PETR4.SA (Petrobras)")
        if "VALE3.SA" in quotes.columns:
            st.write("• VALE3.SA (Vale)")
    with col3:
        st.write("**Tecnologia:**")
        if "WEGE3.SA" in quotes.columns:
            st.write("• WEGE3.SA (WEG)")
        if "B3SA3.SA" in quotes.columns:
            st.write("• B3SA3.SA (B3)")
