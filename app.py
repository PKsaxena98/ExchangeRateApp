import streamlit as st
import requests
import pandas as pd
from database import init_db, insert_rate, fetch_history_df
from forecast import forecast_rates
from streamlit_autorefresh import st_autorefresh
from datetime import datetime, timedelta

# Auto-refresh UI every 60 seconds
st_autorefresh(interval=60 * 1000, key="ui_refresh")

FETCH_INTERVAL_MIN = 15  # fetch API every 15 minutes
# -------------------
# CONFIG
# -------------------
API_KEY = "f1bf37ab732fe0e9e2385cc3"
URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"

st.set_page_config(page_title="Exchange Rate Dashboard", layout="centered")

# Auto-refresh every 60 seconds
st_autorefresh = st.experimental_rerun if st.button("🔄 Refresh Now") else None

# Initialize DB
init_db()

# -------------------
# FETCH LIVE DATA
# -------------------
response = requests.get(URL)
data = response.json()

usd_inr = round(data["conversion_rates"]["INR"], 2)
eur_inr = round(usd_inr / data["conversion_rates"]["EUR"], 2)

insert_rate(usd_inr, eur_inr)

# -------------------
# UI
# -------------------
st.title("💱 Live Exchange Rate Dashboard")

col1, col2 = st.columns(2)
col1.metric("USD → INR", usd_inr)
col2.metric("EUR → INR", eur_inr)

# -------------------
# HISTORICAL DATA
# -------------------
st.subheader("📊 Historical Trend")

history = fetch_history_df()
df = pd.DataFrame(history, columns=["Date", "USD_INR", "EUR_INR"])
df["Date"] = pd.to_datetime(df["Date"])

st.line_chart(df.set_index("Date")[["USD_INR", "EUR_INR"]])

# -------------------
# FORECASTING
# -------------------
st.subheader("🔮 Forecast (Next 5 Steps)")

usd_forecast = forecast_rates(df["USD_INR"])
eur_forecast = forecast_rates(df["EUR_INR"])

forecast_df = pd.DataFrame({
    "USD_INR Forecast": usd_forecast,
    "EUR_INR Forecast": eur_forecast
})

st.write(forecast_df)
