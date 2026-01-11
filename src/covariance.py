import pandas as pd
from returns import compute_returns
from data_loader import load_prices

def compute_covariance(returns: pd.DataFrame) -> pd.DataFrame:
    return returns.cov()

if __name__ == "__main__":
    prices = load_prices("data/prices.csv")
    returns = compute_returns(prices)
    cov = compute_covariance(returns)
    cov.to_csv("data/covariance.csv")
    print("Covariance matrix saved to data/covariance.csv")
