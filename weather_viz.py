#!/usr/bin/env python3
"""
weather_viz.py
Fetches 24-hour temperature data from OpenWeatherMap and plots it using matplotlib.
"""

import os
import sys
import requests
from datetime import datetime
import matplotlib.pyplot as plt
from dateutil import tz

API_URL = "https://api.openweathermap.org/data/2.5/onecall"
API_KEY = os.getenv("OPENWEATHER_API_KEY")  # Set your key in an environment variable

def fetch_weather(lat, lon, api_key):
    params = {
        "lat": lat,
        "lon": lon,
        "exclude": "minutely,alerts,current",
        "units": "imperial",
        "appid": api_key
    }
    r = requests.get(API_URL, params=params, timeout=10)
    r.raise_for_status()
    return r.json()

def plot_hourly(data, title="24-hour Temperature Forecast"):
    hours = data.get("hourly", [])[:24]
    if not hours:
        print("No hourly data returned.")
        return
    times = [datetime.fromtimestamp(h["dt"], tz=tz.tzlocal()) for h in hours]
    temps = [h["temp"] for h in hours]

    plt.figure(figsize=(10, 5))
    plt.plot(times, temps, marker="o")
    plt.fill_between(times, temps, alpha=0.1)
    plt.title(title)
    plt.xlabel("Local time")
    plt.ylabel("Temp (°F)")
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def main():
    if API_KEY is None:
        print("ERROR: Please set the environment variable OPENWEATHER_API_KEY.")
        sys.exit(1)

    # Default to Columbia, SC if no args provided
    if len(sys.argv) >= 3:
        lat = float(sys.argv[1])
        lon = float(sys.argv[2])
    else:
        lat, lon = 34.0007, -81.0348

    print(f"Fetching weather for lat={lat}, lon={lon} ...")
    data = fetch_weather(lat, lon, API_KEY)
    city = data.get("timezone", "Location")
    plot_hourly(data, title=f"24-hour Temp Forecast — {city}")

if __name__ == "__main__":
    main()
