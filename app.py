import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

st.set_page_config(page_title="Demand Forecast Dashboard", layout="wide")

st.title("📊 Demand Forecast Dashboard")

# ---------------- LOAD ----------------
try:
    model = joblib.load("forecast_model.pkl")
    st.success("Model loaded")
except Exception as e:
    st.error(f"Model error: {e}")

try:
    df = pd.read_csv("data.csv", parse_dates=["date"])
    st.success("Data loaded")
except Exception as e:
    st.error(f"Data error: {e}")

# ---------------- SIDEBAR ----------------
st.sidebar.header("Controls")

sku_list = df["sku"].unique()
selected_sku = st.sidebar.selectbox("Select SKU", sku_list)

forecast_days = st.sidebar.slider("Forecast Days", 7, 60, 30)

# ---------------- FILTER ----------------
df_sku = df[df["sku"] == selected_sku].sort_values("date")

st.subheader("📄 Historical Data")
st.dataframe(df_sku.tail(20))

# ---------------- FEATURES (FIXED) ----------------
features = [
    "lag_1", "lag_7", "lag_30",
    "rolling_mean_7", "rolling_mean_30",
    "day_of_week", "week",
    "month", "quarter",
    "dow_sin", "dow_cos",
    "month_sin", "month_cos",
    "on_promo"
]

# ---------------- FORECAST ----------------
history = df_sku.copy()
predictions = []

last_date = history["date"].max()

for i in range(forecast_days):

    current_date = last_date + pd.Timedelta(days=i+1)

    temp = history.copy()
    last_row = temp.iloc[-1:].copy()

    # ---- DATE FEATURES ----
    last_row["date"] = current_date
    last_row["day_of_week"] = current_date.dayofweek
    last_row["week"] = current_date.isocalendar().week
    last_row["month"] = current_date.month
    last_row["quarter"] = current_date.quarter

    # ---- CYCLICAL ----
    last_row["dow_sin"] = np.sin(2 * np.pi * last_row["day_of_week"] / 7)
    last_row["dow_cos"] = np.cos(2 * np.pi * last_row["day_of_week"] / 7)

    last_row["month_sin"] = np.sin(2 * np.pi * last_row["month"] / 12)
    last_row["month_cos"] = np.cos(2 * np.pi * last_row["month"] / 12)

    # ---- LAGS (safe) ----
    last_row["lag_1"] = temp["units"].iloc[-1] if len(temp) >= 1 else 0
    last_row["lag_7"] = temp["units"].iloc[-7] if len(temp) >= 7 else temp["units"].iloc[-1]
    last_row["lag_30"] = temp["units"].iloc[-30] if len(temp) >= 30 else temp["units"].iloc[-1]

    # ---- ROLLING ----
    last_row["rolling_mean_7"] = temp["units"].tail(7).mean()
    last_row["rolling_mean_30"] = temp["units"].tail(30).mean()

    # ---- PROMO (default) ----
    last_row["on_promo"] = 0

    # ---- PREDICT ----
    X_pred = last_row[features]

    try:
        y_pred = model.predict(X_pred)[0]
    except Exception as e:
        st.error(f"Prediction error: {e}")
        break

    predictions.append(y_pred)

    last_row["units"] = y_pred
    history = pd.concat([history, last_row], ignore_index=True)

# ---------------- FORECAST DF ----------------
future_dates = pd.date_range(
    start=last_date + pd.Timedelta(days=1),
    periods=len(predictions)
)

forecast_df = pd.DataFrame({
    "date": future_dates,
    "forecast_units": predictions
})

# ---------------- PLOT ----------------
st.subheader("📈 Forecast Plot")

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(df_sku["date"], df_sku["units"], label="Actual")
ax.plot(forecast_df["date"], forecast_df["forecast_units"], linestyle="--", label="Forecast")

ax.legend()
st.pyplot(fig)

# ---------------- METRICS ----------------
st.subheader("📊 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Avg Demand", round(df_sku["units"].mean(), 2))
col2.metric("Max Demand", round(df_sku["units"].max(), 2))
col3.metric("Forecast Avg", round(forecast_df["forecast_units"].mean(), 2))

# ---------------- TABLE ----------------
st.subheader("📅 Forecast Data")
st.dataframe(forecast_df)