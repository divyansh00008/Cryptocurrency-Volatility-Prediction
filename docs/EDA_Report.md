# Exploratory Data Analysis (EDA) Report

## 1. Data Statistics
- The dataset contains daily records for over 50 cryptocurrencies.
- Numerical features (Volume, Market Cap) show high skewness, requiring log-scaling for better model performance.

## 2. Key Visual Insights
- **Price Trends:** Visualization of close prices showed significant trend shifts and "volatility clusters" where high-variance days follow one another.
- **Correlation:** The Heatmap reveals a strong positive correlation between `volume` and `marketCap`.
- **Volatility Persistence:** 30-day historical volatility is the strongest linear predictor of 7-day future volatility.

## 3. Findings
- Volume spikes often precede volatility increases.
- High-cap coins (BTC/ETH) exhibit much more stable volatility curves than low-cap altcoins.