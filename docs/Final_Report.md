# Final Project Report

## 1. Model Performance Summary
The Random Forest model was evaluated on unseen data with the following results:
- **RMSE (Root Mean Squared Error):** 0.0213
- **MAE (Mean Absolute Error):** 0.0125
- **R² Score:** 0.7387 (The model explains ~74% of the volatility variance).

## 2. Feature Importance
Based on the model's internal ranking:
1. **volatility_30**: Most significant predictor.
2. **liq_ratio**: Second most important, showing liquidity's impact on risk.
3. **SMA_ratio**: Important for capturing trend momentum.

## 3. Conclusions
The project successfully developed a pipeline to forecast crypto risk levels. The model is capable of distinguishing between stable market conditions and high-risk periods, making it a valuable tool for automated risk management.

## 4. Future Improvements
- Inclusion of Sentiment Analysis (Social Media data).
- Testing Deep Learning models like LSTM for longer temporal sequences.