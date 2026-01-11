<<<<<<< HEAD
# Quant Portfolio Optimization (PCA + Mean–Variance)

This project implements a quantitative portfolio optimization pipeline
using Linear Algebra and Machine Learning.

Phase-0 builds the mathematical foundation:
- Price → Returns
- Covariance Matrix
- PCA (Risk Factor Extraction)

## What is PCA in finance?
Stocks are highly correlated. PCA finds the hidden factors
(drivers) behind market movement and removes noise.

## Phase-0 pipeline
prices.csv → returns → covariance → PCA → risk factors

## How to run

1. Install deps  
pip install -r requirements.txt

2. Run notebook  
notebooks/phase0_exploration.ipynb

3. Or run via Python

```bash
python src/data_loader.py
python src/returns.py
python src/covariance.py
python src/pca.py
```

Output
Returns matrix
Covariance matrix
Eigenvalues (risk contribution)
Explained variance plot
=======
# quant-pca-portfolio
Portfolio Optimization with PCA + Mean–Variance
>>>>>>> 1ff54f545235676d13459ef93e291278a02eebd6
