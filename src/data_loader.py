import pandas as pd
import yfinance as yf
import os

def download_prices(tickers, start, end, filename):
    data = yf.download(tickers, start=start, end=end)["Adj Close"]
    data.to_csv(filename)
    return data

def load_prices(filename):
    if not os.path.exists(filename):
        raise FileNotFoundError(f"{filename} not found. Run download_prices first.")
    return pd.read_csv(filename, index_col=0, parse_dates=True)

if __name__ == "__main__":
    TICKERS = ["AAPL", "MSFT", "GOOGL", "AMZN", "META", "JPM", "BAC", "TSLA", "NVDA", "KO"]
    START = "2020-01-01"
    END = "2024-01-01"
    FILENAME = "data/prices.csv"
    download_prices(TICKERS, START, END, FILENAME)
    print(f"Prices saved to {FILENAME}")
