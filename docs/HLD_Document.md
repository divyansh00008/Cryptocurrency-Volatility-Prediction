# High-Level Design (HLD) - Crypto Volatility Prediction

## 1. System Overview
The goal of this system is to provide a predictive tool for financial risk management by forecasting 7-day volatility in cryptocurrency markets.

## 2. Architecture
- **Client Layer:** Streamlit Web Dashboard.
- **Processing Layer:** Feature engineering and scaling pipeline.
- **Model Layer:** Random Forest Regressor (trained on 50+ coins).

## 3. Tech Stack
- **Language:** Python
- **Libraries:** Pandas, Scikit-Learn, Joblib, Streamlit.