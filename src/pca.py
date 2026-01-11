import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from covariance import compute_covariance
from returns import compute_returns
from data_loader import load_prices

def run_pca(cov_matrix: pd.DataFrame, n_components: int = None):
    eigvals, eigvecs = np.linalg.eigh(cov_matrix)
    idx = np.argsort(eigvals)[::-1]
    eigvals = eigvals[idx]
    eigvecs = eigvecs[:, idx]
    if n_components:
        eigvals = eigvals[:n_components]
        eigvecs = eigvecs[:, :n_components]
    return eigvals, eigvecs

def plot_explained_variance(eigvals):
    total = np.sum(eigvals)
    explained = eigvals / total
    plt.figure(figsize=(8,4))
    plt.bar(range(1, len(eigvals)+1), explained*100)
    plt.xlabel('Principal Component')
    plt.ylabel('Explained Variance (%)')
    plt.title('PCA Explained Variance')
    plt.show()

if __name__ == "__main__":
    prices = load_prices("data/prices.csv")
    returns = compute_returns(prices)
    cov = compute_covariance(returns)
    eigvals, eigvecs = run_pca(cov)
    print("Eigenvalues:", eigvals)
    plot_explained_variance(eigvals)
