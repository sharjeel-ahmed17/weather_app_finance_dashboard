import requests, os
from dotenv import load_dotenv
from cache.cache_utils import get_cached, set_cache

load_dotenv()
API_KEY = os.getenv("OPEN_WEATHER_MAP_API_KEY")
CURRENT_URL = os.getenv("OPEN_WEATHER_MAP_BASE_URL")
FORECAST_URL = os.getenv("FORECAST_URL")

def fetch_current_weather(city):
    cache_key = f"weather_current_{city.lower()}"
    cached = get_cached(cache_key)
    if cached:
        return cached

    params = {"q": city, "appid": API_KEY, "units": "metric"}
    res = requests.get(CURRENT_URL, params=params)
    if res.status_code == 200:
        data = res.json()
        set_cache(cache_key, data)
        return data
    return None

def fetch_forecast(city):
    cache_key = f"weather_forecast_{city.lower()}"
    cached = get_cached(cache_key)
    if cached:
        return cached

    params = {"q": city, "appid": API_KEY, "units": "metric"}
    res = requests.get(FORECAST_URL, params=params)
    if res.status_code == 200:
        data = res.json()
        set_cache(cache_key, data)
        return data
    return None
