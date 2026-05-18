import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import yfinance as yf
import os

# Create folders
os.makedirs("outputs", exist_ok=True)
os.makedirs("images", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# -----------------------------
# USER INPUT
# -----------------------------
ticker = input("Enter Stock Ticker Symbol: ").upper()

start_date = "2023-01-01"
end_date = "2025-01-01"

# -----------------------------
# FETCH STOCK DATA
# -----------------------------
print("\nFetching stock data...")

try:
    df = yf.download(ticker, start=start_date, end=end_date)

    if df.empty:
        raise Exception("No data found.")

    df.to_csv(f"data/{ticker}_stock_data.csv")

except Exception as e:
    print("API failed. Trying CSV fallback...")
    csv_path = input("Enter CSV file path: ")
    df = pd.read_csv(csv_path)

# -----------------------------
# DATA CLEANING
# -----------------------------
print("\nCleaning data...")

df.dropna(inplace=True)

# -----------------------------
# HANDLE MULTI-INDEX COLUMNS
# -----------------------------
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

# -----------------------------
# DAILY RETURNS
# -----------------------------
df["Daily_Return"] = df["Close"].pct_change()

# -----------------------------
# MOVING AVERAGES
# -----------------------------
df["MA20"] = df["Close"].rolling(window=20).mean()
df["MA50"] = df["Close"].rolling(window=50).mean()

# -----------------------------
# VOLATILITY
# -----------------------------
volatility = df["Daily_Return"].std()

# -----------------------------
# HIGH/LOW ANALYSIS
# -----------------------------
highest_price = df["High"].max()
lowest_price = df["Low"].min()

# Convert to float
highest_price = float(highest_price)
lowest_price = float(lowest_price)
volatility = float(volatility)

# -----------------------------
# SUMMARY
# -----------------------------
print("\n========== STOCK SUMMARY ==========")

print(f"Ticker: {ticker}")
print(f"Highest Price: {highest_price:.2f}")
print(f"Lowest Price: {lowest_price:.2f}")
print(f"Volatility: {volatility:.4f}")

# -----------------------------
# PRICE TREND CHART
# -----------------------------
plt.figure(figsize=(12,6))

plt.plot(df["Close"], label="Closing Price")
plt.plot(df["MA20"], label="20-Day MA")
plt.plot(df["MA50"], label="50-Day MA")

plt.title(f"{ticker} Stock Price Analysis")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()

plt.savefig(f"images/{ticker}_moving_average.png")

# -----------------------------
# DAILY RETURNS DISTRIBUTION
# -----------------------------
plt.figure(figsize=(10,5))

sns.histplot(df["Daily_Return"].dropna(), bins=50)

plt.title("Daily Returns Distribution")

plt.savefig(f"images/{ticker}_returns_distribution.png")

# -----------------------------
# SAVE REPORT
# -----------------------------
summary = {
    "Ticker": ticker,
    "Highest Price": highest_price,
    "Lowest Price": lowest_price,
    "Volatility": volatility
}

report_df = pd.DataFrame([summary])

report_df.to_csv(f"reports/{ticker}_summary_report.csv", index=False)

print("\nAnalysis completed successfully!")
print("\nCharts saved in images/")
print("Reports saved in reports/")