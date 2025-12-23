# Pipeline Architecture: Cryptocurrency Volatility Prediction



### 1. Component Descriptions

### Stage A: Data Ingestion
- **Source:** Historical OHLCV (Open, High, Low, Close, Volume) data in CSV format.
- **Process:** Loading raw data into a Pandas DataFrame.

### Stage B: Data Preprocessing
- **Cleaning:** Dropping redundant columns and handling null values.
- **Time-Series:** Converting timestamps into periodic features (Year, Month, Day, Hour).

### Stage C: Feature Engineering
- **Calculations:** Log returns, 7-day rolling standard deviation (Target), and 30-day historical volatility.
- **Technical Indicators:** Simple Moving Averages (SMA) and Liquidity Ratios.

### Stage D: Transformation
- **Scaling:** Normalizing numerical data using `StandardScaler`.
- **Encoding:** Converting categorical asset names via `OneHotEncoder`.

### Stage E & F: Modeling & Artifacts
- **Algorithm:** Training a Random Forest Regressor.
- **Serialization:** Saving the model, scaler, and encoder as `.pkl` files for deployment.

### Stage G: Inference Layer
- **Interface:** Streamlit application providing real-time volatility forecasts based on user input.