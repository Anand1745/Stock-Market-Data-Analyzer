import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt

st.title("Stock Market Data Analyzer")

ticker = st.text_input("Enter Stock Symbol", "AAPL")

data = yf.download(ticker, start="2023-01-01")

st.write(data.head())

fig, ax = plt.subplots(figsize=(12,6))

ax.plot(data["Close"])

ax.set_title(f"{ticker} Closing Prices")

st.pyplot(fig)