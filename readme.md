# 📈 Cryptocurrency Volatility Prediction System

A machine learning-based dashboard that predicts the 7-day rolling volatility of various cryptocurrencies using historical market data. This project leverages a Random Forest Regressor to provide risk management insights for traders and investors.

---

## 📂 Project Structure

```text
cryptocurrency/
├── data/               # Raw and processed historical CSV data
├── docs/               # Technical documentation (HLD, LLD, Reports)
├── flowchart/          # System architecture and logic diagrams
├── models/             # Serialized ML artifacts (.pkl files)
├── notebooks/          # Jupyter Notebooks for EDA and Model Training
├── src/                # Application source code
│   └── app.py          # Streamlit Dashboard implementation
├── requirements.txt    # Project dependencies
└── README.md           # Project overview and setup guide

🛠️ Setup Instructions
1. Prerequisites
Ensure you have Python 3.10+ installed on your system.

2. Clone and Navigate


cd cryptocurrency


3. Environment Setup
Create and activate a virtual environment to keep dependencies isolated:


# Create venv
python -m venv venv


# Activate (Mac/Linux)
source venv/bin/activate


4. Install Dependencies


pip install -r requirements.txt


5. Prepare Model Artifacts
Ensure your model files are located in the models/ directory:

volatility_model.pkl

scaler.pkl

encoder.pkl


🚀 Running the Application
To launch the Streamlit dashboard, run the following command from the root directory:


streamlit run src/app.py


📊 Model Overview
Algorithm: Random Forest Regressor

Target: 7-Day Rolling Volatility

Features: Log Returns, SMA Ratios, Liquidity Ratios, and Cyclic Time Features.

Performance: Achieved an R² score of ~0.74 on the test dataset.


📜 Documentation
Detailed technical reports are available in the docs/ folder:

HLD: High-Level System Architecture.

LLD: Technical logic and preprocessing details.

Pipeline Architecture: End-to-end data flow.

EDA Report: Market insights and visual analysis.


