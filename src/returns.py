import pandas as pd
from data_loader import load_prices

def compute_returns(prices: pd.DataFrame) -> pd.DataFrame:
    return prices.pct_change().dropna()

if __name__ == "__main__":
    prices = load_prices("data/prices.csv")
    returns = compute_returns(prices)
    returns.to_csv("data/returns.csv")
    print("Returns matrix saved to data/returns.csv")
