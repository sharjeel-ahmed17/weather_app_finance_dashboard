import requests, os
from dotenv import load_dotenv
from cache.cache_utils import get_cached, set_cache

load_dotenv()
API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
BASE_URL = os.getenv("ALPHA_VANTAGE_BASE_URL")

def fetch_stock_data(symbol, interval="60min", output_size="compact"):
    cache_key = f"stock_{symbol.upper()}_{interval}_{output_size}"
    cached = get_cached(cache_key)
    if cached:
        return cached

    params = {
        "function": "TIME_SERIES_INTRADAY",
        "symbol": symbol,
        "interval": interval,
        "apikey": API_KEY,
        "outputsize": output_size
    }
    res = requests.get(BASE_URL, params=params)
    if res.status_code == 200:
        data = res.json()
        ts_key = [k for k in data.keys() if "Time Series" in k]
        if ts_key:
            ts_data = data[ts_key[0]]
            set_cache(cache_key, ts_data)
            return ts_data
    return None
