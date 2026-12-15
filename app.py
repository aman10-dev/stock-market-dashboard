# Real-Time Stock Market Dashboard
# Technologies: Python, Pandas, Plotly, yfinance, Streamlit

import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

# ---------- PAGE SETUP ----------
st.set_page_config(page_title="Stock Market Dashboard", layout="wide")
st.title("📈 Real-Time Stock Market Dashboard")

# ---------- SIDEBAR (user inputs) ----------
st.sidebar.header("Choose Stock")
ticker = st.sidebar.text_input("Stock symbol", "AAPL").upper()
# Indian stocks: add .NS  (example: TCS.NS, RELIANCE.NS, INFY.NS)

period = st.sidebar.selectbox(
    "Time period", ["1d", "5d", "1mo", "3mo", "6mo", "1y", "5y"], index=3
)
interval = st.sidebar.selectbox("Interval", ["1m", "5m", "15m", "1h", "1d"], index=4)
show_ma = st.sidebar.checkbox("Show moving averages (20 & 50)", value=True)

# ---------- GET DATA ----------
@st.cache_data(ttl=60)  # refresh data every 60 seconds
def load_data(symbol, period, interval):
    data = yf.download(symbol, period=period, interval=interval, progress=False)
    # newer yfinance versions return multi-level columns, so flatten them
    if hasattr(data.columns, "levels"):
        data.columns = data.columns.get_level_values(0)
    return data


df = load_data(ticker, period, interval)

# ---------- SHOW RESULTS ----------
if df.empty:
    st.error("No data found. Check the stock symbol or try a different period/interval.")
else:
    # Financial indicators
    latest = float(df["Close"].iloc[-1])
    first = float(df["Close"].iloc[0])
    change = latest - first
    percent = (change / first) * 100

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Latest Price", f"{latest:.2f}", f"{percent:.2f}%")
    col2.metric("Highest", f"{df['High'].max():.2f}")
    col3.metric("Lowest", f"{df['Low'].min():.2f}")
    col4.metric("Volume (last)", f"{int(df['Volume'].iloc[-1]):,}")

    # Moving averages
    df["MA20"] = df["Close"].rolling(20).mean()
    df["MA50"] = df["Close"].rolling(50).mean()

    # Candlestick chart
    fig = go.Figure()
    fig.add_trace(
        go.Candlestick(
            x=df.index,
            open=df["Open"],
            high=df["High"],
            low=df["Low"],
            close=df["Close"],
            name="Price",
        )
    )
    if show_ma:
        fig.add_trace(go.Scatter(x=df.index, y=df["MA20"], name="MA 20"))
        fig.add_trace(go.Scatter(x=df.index, y=df["MA50"], name="MA 50"))

    fig.update_layout(
        title=f"{ticker} Price Chart",
        xaxis_rangeslider_visible=False,
        height=550,
    )
    st.plotly_chart(fig, use_container_width=True)

    # Volume chart
    vol_fig = go.Figure(go.Bar(x=df.index, y=df["Volume"], name="Volume"))
    vol_fig.update_layout(title="Trading Volume", height=300)
    st.plotly_chart(vol_fig, use_container_width=True)

    # Raw data table
    with st.expander("See raw data"):
        st.dataframe(df.tail(50))

st.caption("Data source: Yahoo Finance (via yfinance). Not financial advice.")
