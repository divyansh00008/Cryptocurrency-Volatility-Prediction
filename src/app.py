import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Crypto Volatility Predictor", layout="wide", page_icon="📈")

# --- CUSTOM CSS FOR STYLING ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #007bff; color: white; }
    </style>
    """, unsafe_allow_html=True)

# --- LOAD ASSETS ---
# Using @st.cache_resource so the model only loads once
@st.cache_resource
def load_ml_assets():
    # Adjust paths if running from the root or src directory
    model_path = "models/volatility_model.pkl"
    scaler_path = "models/scaler.pkl"
    encoder_path = "models/encoder.pkl"
    
    # Error handling for missing files
    if not all(os.path.exists(p) for p in [model_path, scaler_path, encoder_path]):
        st.error("Error: Model files not found in /models directory. Please run the training notebook first.")
        st.stop()
        
    return joblib.load(model_path), joblib.load(scaler_path), joblib.load(encoder_path)

model, scaler, encoder = load_ml_assets()

# --- SIDEBAR INPUTS ---
st.sidebar.header("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Prediction Dashboard", "About the Model"])

if page == "Home":
    st.title("🚀 Cryptocurrency Volatility Forecasting")
    # st.image("https://img.freepik.com/free-vector/cryptocurrency-trading-concept_23-2148858223.jpg", width=600)
    st.write("""
    Volatility is a key metric for traders and risk managers. This application leverages a **Random Forest Regressor** to predict the 7-day rolling volatility of 50+ cryptocurrencies based on historical market trends.
    """)
    st.info("Use the sidebar to navigate to the Prediction Dashboard.")

elif page == "Prediction Dashboard":
    st.title("🔍 Real-Time Volatility Prediction")
    st.markdown("Enter current market data to generate a forecast.")

    # User Input Grid
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Asset Details")
        crypto_choice = st.selectbox("Select Cryptocurrency", encoder.categories_[0])
        market_cap = st.number_input("Market Cap ($)", min_value=0.0, value=500000000.0)
        volume = st.number_input("24h Volume ($)", min_value=0.0, value=25000000.0)

    with col2:
        st.subheader("Price Data (Daily)")
        open_p = st.number_input("Open Price", value=100.0)
        close_p = st.number_input("Close Price", value=105.0)
        high_p = st.number_input("High Price", value=110.0)
        low_p = st.number_input("Low Price", value=98.0)

    # Secondary Features (Approximated for Demo)
    st.divider()
    st.subheader("Technical Indicators (Optional)")
    vol_30 = st.slider("Historical 30-Day Volatility", 0.0, 0.5, 0.05)
    
    if st.button("Generate Prediction"):
        # 1. Feature Engineering (Match the 18 columns in your num_cols)
        # We use current inputs to estimate features like liq_ratio and dollar_volume
        liq_ratio = volume / market_cap if market_cap != 0 else 0
        dollar_vol = close_p * volume
        log_ret = np.log(close_p / open_p)
        
        # Creating the input vector (must match your model's expected order)
        num_features = np.array([[
            open_p, high_p, low_p, close_p, volume, market_cap,
            log_ret, log_ret, vol_30, close_p, close_p, 1.0, # placeholder for sma_ratio
            dollar_vol, liq_ratio, 0.0, 0.0, 0.0, 0.0 # placeholders for time/change features
        ]])

        # 2. Transformation
        scaled_num = scaler.transform(num_features)
        encoded_cat = encoder.transform([[crypto_choice]]).toarray()
        final_input = np.hstack([scaled_num, encoded_cat])

        # 3. Prediction
        prediction = model.predict(final_input)[0]

        # 4. Results Display
        st.success(f"### Predicted 7-Day Volatility: **{prediction:.4f}**")
        
        # Risk Assessment logic
        if prediction > 0.06:
            st.warning("⚠️ **High Risk Alert:** The model predicts a high volatility period. Consider hedging your positions.")
        elif prediction > 0.03:
            st.info("ℹ️ **Moderate Volatility:** Normal market conditions expected.")
        else:
            st.balloons()
            st.write("✅ **Low Volatility:** Market is showing high stability.")

elif page == "About the Model":
    st.title("📝 Technical Overview")
    st.write("""
    - **Algorithm:** Random Forest Regressor (Ensemble Method)
    - **Dataset:** Daily OHLCV data for 50+ cryptocurrencies.
    - **Evaluation Metric (R²):** 0.7387
    - **Pipeline:** Automated preprocessing → Scaling → One-Hot Encoding → Inference.
    """)
    st.image("https://scikit-learn.org/stable/_images/sphx_glr_plot_adaboost_regression_001.png", caption="Model Logic visualization example")