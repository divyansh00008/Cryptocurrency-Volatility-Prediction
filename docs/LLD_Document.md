# Low-Level Design (LLD) - Crypto Volatility Prediction

## 1. Data Preprocessing Logic
- **Missing Values:** Rows with null values in price and volume are dropped using `df.dropna()`.
- **Infinities:** Financial ratios (like liquidity) resulting in `inf` are replaced with `NaN` and then handled via clipping to the 1st and 99th percentiles.
- **Scaling:** `StandardScaler` is fitted on the training set and applied to all 18 numerical features to ensure zero mean and unit variance.

## 2. Feature Engineering Specifics
- **Target Variable:** `volatility_7` (7-day rolling standard deviation of log returns).
- **Log Returns:** $r_t = \ln(Close_t / Close_{t-1})$.
- **Technical Indicators:** - SMA Ratio: `sma_7 / sma_30`.
    - Liquidity Ratio: `volume / marketCap`.
- **Cyclic Encoding:** `hour_sin` and `hour_cos` used to preserve the 24-hour periodic nature of time.

## 3. Model Implementation
- **Algorithm:** RandomForestRegressor from `sklearn.ensemble`.
- **Hyperparameters:** `n_estimators=300`, `max_depth=15`, `random_state=42`.
- **Validation:** 80-20 split with `shuffle=False` to respect the time-series nature of the data.