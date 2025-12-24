import json
import os

CACHE_FILE = "cache/cache.json"

def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r") as f:
            return json.load(f)
    return {}

def save_cache(cache_data):
    os.makedirs(os.path.dirname(CACHE_FILE), exist_ok=True)
    with open(CACHE_FILE, "w") as f:
        json.dump(cache_data, f, indent=4)

def get_cached(key):
    cache_data = load_cache()
    return cache_data.get(key)

def set_cache(key, value):
    cache_data = load_cache()
    cache_data[key] = value
    save_cache(cache_data)
