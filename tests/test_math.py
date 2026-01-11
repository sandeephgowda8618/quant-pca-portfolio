import pandas as pd
import numpy as np
from src.returns import compute_returns
from src.covariance import compute_covariance
from src.pca import run_pca

def test_returns():
    prices = pd.DataFrame({"A": [100, 110, 121], "B": [200, 220, 242]})
    returns = compute_returns(prices)
    assert np.allclose(returns.iloc[0], [0.1, 0.1])
    assert np.allclose(returns.iloc[1], [0.1, 0.1])

def test_covariance():
    returns = pd.DataFrame({"A": [0.1, 0.2, 0.3], "B": [0.1, 0.2, 0.3]})
    cov = compute_covariance(returns)
    assert np.allclose(cov.values, np.full((2,2), cov.values[0,0]))

def test_pca():
    cov = np.array([[2, 0.5], [0.5, 1]])
    eigvals, eigvecs = run_pca(pd.DataFrame(cov), n_components=2)
    assert len(eigvals) == 2
    assert eigvecs.shape == (2,2)
