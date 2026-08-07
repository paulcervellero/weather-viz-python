#!/usr/bin/env python3
"""
WeatherViz

Fetch hourly weather forecast data from OpenWeather and visualize
the next 24 hours of temperature data using Matplotlib.
"""

import argparse
import os
import sys
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt
import requests
from dateutil import tz


DEFAULT_LAT = 34.0007
DEFAULT_LON = -81.0348

DEFAULT_API_URL = "https://api.openweathermap.org/data/3.0/onecall"

API_URL = os.getenv("OPENWEATHER_API_URL", DEFAULT_API_URL)
API_KEY = os.getenv("OPENWEATHER_API_KEY")


def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Visualize the next 24 hours of temperature forecast data."
    )

    parser.add_argument(
        "--lat",
        type=float,
        default=DEFAULT_LAT,
        help=f"Latitude (default: {DEFAULT_LAT}, Columbia, SC)",
    )

    parser.add_argument(
        "--lon",
        type=float,
        default=DEFAULT_LON,
        help=f"Longitude (default: {DEFAULT_LON}, Columbia, SC)",
    )

    parser.add_argument(
        "--units",
        choices=["imperial", "metric"],
        default="imperial",
        help="Temperature units: imperial or metric (default: imperial)",
    )

    parser.add_argument(
        "--output",
        type=Path,
        help="Optional path for saving the plot instead of displaying it.",
    )

    return parser.parse_args()


def validate_coordinates(lat, lon):
    """Validate latitude and longitude ranges."""
    if not -90 <= lat <= 90:
        raise ValueError("Latitude must be between -90 and 90 degrees.")

    if not -180 <= lon <= 180:
        raise ValueError("Longitude must be between -180 and 180 degrees.")


def fetch_weather(lat, lon, api_key, units):
    """Fetch weather forecast data from OpenWeather."""
    params = {
        "lat": lat,
        "lon": lon,
        "exclude": "current,minutely,daily,alerts",
        "units": units,
        "appid": api_key,
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=10,
        )
        response.raise_for_status()

    except requests.exceptions.Timeout as exc:
        raise RuntimeError(
            "The OpenWeather request timed out. Please try again."
        ) from exc

    except requests.exceptions.ConnectionError as exc:
        raise RuntimeError(
            "Unable to connect to OpenWeather. Check your internet connection."
        ) from exc

    except requests.exceptions.HTTPError as exc:
        status = exc.response.status_code if exc.response is not None else None

        if status == 401:
            message = "OpenWeather rejected the API key."
        elif status == 429:
            message = "OpenWeather API rate limit exceeded."
        else:
            message = f"OpenWeather returned HTTP error {status}."

        raise RuntimeError(message) from exc

    except requests.exceptions.RequestException as exc:
        raise RuntimeError(
            f"Weather request failed: {exc}"
        ) from exc

    try:
        return response.json()
    except ValueError as exc:
        raise RuntimeError(
            "OpenWeather returned an invalid JSON response."
        ) from exc


def extract_hourly_forecast(data, count=24):
    """Extract timestamps and temperatures from hourly forecast data."""
    hourly = data.get("hourly")

    if not hourly:
        raise ValueError("No hourly forecast data was returned.")

    hourly = hourly[:count]

    timezone_offset = data.get("timezone_offset", 0)
    forecast_tz = tz.tzoffset("forecast", timezone_offset)

    times = [
        datetime.fromtimestamp(entry["dt"], tz=forecast_tz)
        for entry in hourly
    ]

    temperatures = [entry["temp"] for entry in hourly]

    return times, temperatures


def plot_hourly(
    times,
    temperatures,
    title,
    units="imperial",
    output=None,
):
    """Create the hourly temperature visualization."""
    unit_symbol = "F" if units == "imperial" else "C"

    plt.figure(figsize=(10, 5))
    plt.plot(times, temperatures, marker="o")
    plt.fill_between(times, temperatures, alpha=0.1)

    plt.title(title)
    plt.xlabel("Local Time")
    plt.ylabel(f"Temperature (°{unit_symbol})")
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()

    if output:
        plt.savefig(output, dpi=150, bbox_inches="tight")
        plt.close()
        print(f"Saved forecast plot to {output}")
    else:
        plt.show()


def main():
    args = parse_args()

    if not API_KEY:
        print(
            "ERROR: OPENWEATHER_API_KEY is not set.\n"
            "Set the environment variable before running WeatherViz.",
            file=sys.stderr,
        )
        return 1

    try:
        validate_coordinates(args.lat, args.lon)

        print(
            f"Fetching forecast for "
            f"lat={args.lat}, lon={args.lon}..."
        )

        data = fetch_weather(
            args.lat,
            args.lon,
            API_KEY,
            args.units,
        )

        times, temperatures = extract_hourly_forecast(data)

        location = data.get("timezone", "Selected Location")

        plot_hourly(
            times,
            temperatures,
            title=f"24-Hour Temperature Forecast — {location}",
            units=args.units,
            output=args.output,
        )

    except (ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
