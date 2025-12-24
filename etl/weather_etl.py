import pandas as pd
from datetime import datetime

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
