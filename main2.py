

# main.py
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import requests
from datetime import datetime
from functools import lru_cache
from dotenv import load_dotenv
import os
load_dotenv()
# -----------------------------
# Seaborn Style
sns.set(style="whitegrid")

# -----------------------------
# OpenWeatherMap API Key

API_KEY = os.getenv("OPEN_WEATHER_MAP_API_KEY") # <-- Replace with your API key
CURRENT_URL = os.getenv("OPEN_WEATHER_MAP_BASE_URL")
FORECAST_URL = os.getenv("FORECAST_URL")

# -----------------------------
# Caching function
@st.cache_data(show_spinner=False)
def fetch_current_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    res = requests.get(CURRENT_URL, params=params)
    if res.status_code == 200:
        return res.json()
    return None

@st.cache_data(show_spinner=False)
def fetch_forecast(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    res = requests.get(FORECAST_URL, params=params)
    if res.status_code == 200:
        return res.json()
    return None

# -----------------------------
# Helper functions
def parse_current_weather(data):
    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]
    wind = data.get("wind", {})
    sys = data.get("sys", {})

    df = pd.DataFrame({
        "Parameter": [
            "City", "Country", "Weather", "Description", 
            "Temperature (°C)", "Feels Like (°C)", "Humidity (%)",
            "Pressure (hPa)", "Wind Speed (m/s)", "Sunrise", "Sunset"
        ],
        "Value": [
            data.get("name"),
            sys.get("country"),
            weather.get("main"),
            weather.get("description"),
            main.get("temp"),
            main.get("feels_like"),
            main.get("humidity"),
            main.get("pressure"),
            wind.get("speed"),
            datetime.fromtimestamp(sys.get("sunrise")).strftime("%H:%M:%S") if sys.get("sunrise") else None,
            datetime.fromtimestamp(sys.get("sunset")).strftime("%H:%M:%S") if sys.get("sunset") else None,
        ]
    })
    return df

def parse_forecast(data):
    """Parse forecast data to dataframe"""
    forecast_list = data.get("list", [])
    df = pd.DataFrame([{
        "Datetime": datetime.fromtimestamp(item['dt']),
        "Temperature (°C)": item['main']['temp'],
        "Feels Like (°C)": item['main']['feels_like'],
        "Humidity (%)": item['main']['humidity'],
        "Weather": item['weather'][0]['main'],
        "Description": item['weather'][0]['description'],
        "Wind Speed (m/s)": item['wind']['speed']
    } for item in forecast_list])
    return df

def plot_forecast(df, city):
    """Plot temperature, humidity and wind trends"""
    fig, ax1 = plt.subplots(figsize=(12,6))

    # Temperature & Feels Like
    ax1.plot(df['Datetime'], df['Temperature (°C)'], color='red', marker='o', label='Temp')
    ax1.plot(df['Datetime'], df['Feels Like (°C)'], color='orange', marker='x', label='Feels Like')
    ax1.set_ylabel("Temperature (°C)", color='red')
    ax1.set_xticklabels(df['Datetime'], rotation=45, ha='right')
    
    # Humidity
    ax2 = ax1.twinx()
    ax2.plot(df['Datetime'], df['Humidity (%)'], color='blue', marker='s', label='Humidity')
    ax2.set_ylabel("Humidity (%)", color='blue')
    ax2.set_ylim(0,100)

    plt.title(f"5-Day Forecast for {city.title()}")
    fig.tight_layout()
    return fig

# -----------------------------
# Streamlit App
st.set_page_config(page_title="Advanced Weather App", layout="wide")
st.title("🌦️ Advanced Weather App")
st.markdown("Get current weather and 5-day forecast for any city!")

# User input
city = st.text_input("Enter city name:")

if city:
    # Current weather
    current_data = fetch_current_weather(city)
    if current_data:
        st.subheader(f"Current Weather in {city.title()}")
        df_current = parse_current_weather(current_data)
        st.dataframe(df_current)

        # Forecast
        forecast_data = fetch_forecast(city)
        if forecast_data:
            df_forecast = parse_forecast(forecast_data)
            st.subheader(f"5-Day / 3-Hour Forecast for {city.title()}")
            st.dataframe(df_forecast)

            # Plot forecast
            st.subheader("Forecast Visualization")
            fig = plot_forecast(df_forecast, city)
            st.pyplot(fig)
        else:
            st.error("Forecast data not available.")
    else:
        st.error("City not found or API error. Please check the city name!")

st.markdown("---")
st.caption("")
