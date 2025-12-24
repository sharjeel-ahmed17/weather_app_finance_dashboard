import streamlit as st
import time
import pandas as pd

from api_client.weather_api import fetch_current_weather, fetch_forecast
from api_client.finance_api import fetch_stock_data
from etl.weather_etl import parse_current_weather, parse_forecast
from etl.finance_etl import parse_stock_data
from analysis.weather_analysis import plot_forecast
from analysis.finance_analysis import plot_stock


# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Dynamic ETL & Analysis App", layout="wide")
st.title("📊 Dynamic ETL & Data Analysis System")

# ---------------- SIDEBAR CONTROLS ----------------
dataset = st.sidebar.selectbox(
    "Select Dataset",
    ["Weather", "Finance/Stocks"]
)

auto_refresh = st.sidebar.checkbox("Enable Auto-Refresh")
refresh_interval = st.sidebar.slider(
    "Refresh Interval (seconds)",
    min_value=10,
    max_value=600,
    value=60
)

# Manual refresh (recommended)
if st.sidebar.button("🔄 Refresh Data Now"):
    st.rerun()

# Auto refresh (SAFE + MODERN)
if auto_refresh:
    time.sleep(refresh_interval)
    st.rerun()

# =================================================
# ==================== WEATHER =====================
# =================================================
if dataset == "Weather":
    st.subheader("🌦 Weather Data")

    city = st.text_input("Enter city name:")

    if city:
        current_data = fetch_current_weather(city)

        if current_data:
            st.markdown("### Current Weather")
            df_current = parse_current_weather(current_data)
            st.dataframe(df_current, use_container_width=True)

            forecast_data = fetch_forecast(city)

            if forecast_data:
                df_forecast = parse_forecast(forecast_data)

                st.markdown("### 5-Day / 3-Hour Forecast")
                st.dataframe(df_forecast, use_container_width=True)

                st.markdown("### Forecast Analysis")
                st.plotly_chart(
                    plot_forecast(df_forecast, city),
                    use_container_width=True
                )
            else:
                st.error("Forecast data not available.")
        else:
            st.error("❌ Invalid city name or API error.")

# =================================================
# ================= FINANCE / STOCKS ==============
# =================================================
elif dataset == "Finance/Stocks":
    st.subheader("📈 Stock Market Data")

    symbol = st.text_input("Enter stock symbol (e.g., AAPL):").upper()
    interval = st.selectbox(
        "Select time interval",
        ["1min", "5min", "15min", "30min", "60min"]
    )
    output_size = st.selectbox(
        "Select output size",
        ["compact (latest 100 points)", "full (all available points)"]
    )

    if symbol:
        size_param = "compact" if output_size.startswith("compact") else "full"
        stock_data = fetch_stock_data(symbol, interval, output_size=size_param)

        if stock_data:
            df_stock = parse_stock_data(stock_data)
            df_stock.index = pd.to_datetime(df_stock.index)
            df_stock.sort_index(inplace=True)

            # Date range picker
            min_date = df_stock.index.min().date()
            max_date = df_stock.index.max().date()

            start_date, end_date = st.date_input(
                "Select date range:",
                value=(min_date, max_date),
                min_value=min_date,
                max_value=max_date
            )

            df_filtered = df_stock.loc[
                (df_stock.index.date >= start_date)
                & (df_stock.index.date <= end_date)
            ]

            st.markdown(
                f"### {symbol} Stock Data ({start_date} → {end_date})"
            )

            st.dataframe(df_filtered, use_container_width=True)

            if not df_filtered.empty:
                st.plotly_chart(
                    plot_stock(df_filtered, symbol),
                    use_container_width=True
                )
            else:
                st.warning("No data available for selected date range.")
        else:
            st.error("❌ Invalid stock symbol or API limit exceeded.")
