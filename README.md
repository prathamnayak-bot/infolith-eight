# 📊 Demand Forecasting using LightGBM

## 🚀 Overview

This project builds an end-to-end **time series demand forecasting system** using:

- Feature engineering (lags, rolling statistics)
- Baseline models (Naive, Moving Average)
- Machine Learning model (LightGBM)
- Recursive forecasting for future demand
- Interactive dashboard using Streamlit

The goal is to predict **future product demand (units sold)** and enable better business decisions.

---

## 🎯 Problem Statement

Forecast daily demand for a given SKU using historical sales data while handling:

- Seasonality
- Promotions
- Demand fluctuations
- Anomalies in recent data

---

## 🧱 Project Pipeline

### 1️⃣ Data Preparation
- Cleaned missing values (filled with 0)
- Converted date column to datetime
- Sorted data by SKU and date

---

### 2️⃣ Feature Engineering

Created time-series features:

#### Lag Features
- `lag_1`, `lag_7`, `lag_14`, `lag_28`

#### Rolling Statistics
- `rolling_mean_7`
- `rolling_std_7`

#### Calendar Features
- Day of week
- Month
- Week of year
- Weekend indicator

#### Advanced Features
- Trend feature
- Momentum (lag differences)
- Promotion-related features

---

### 3️⃣ Baseline Models

- Naive Model (last value)
- Moving Average Model (7-day)

Used as benchmark for ML model performance.

---

### 4️⃣ Machine Learning Model

Used **LightGBM Regressor**:

- Handles non-linear patterns
- Efficient for large datasets
- Works well with tabular + time features

---

### 5️⃣ Model Evaluation

Metrics used:

- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- MASE (Mean Absolute Scaled Error)

✅ Goal: outperform naive baseline

---

### 6️⃣ Forecasting Strategy

Used:

> **Recursive Multi-step Forecasting**

- Predict next day
- Feed prediction back into model
- Repeat for 30 days

---

### 7️⃣ Model Saving

```python
joblib.dump(model, "forecast_model.pkl")
