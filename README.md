# WeatherViz

A Python command-line weather visualization tool that retrieves hourly forecast data from OpenWeather and visualizes the next 24 hours of temperature data using Matplotlib.

WeatherViz demonstrates REST API integration, JSON processing, command-line application design, environment-variable configuration, time-series processing, error handling, and data visualization in Python.

---

## Features

- Retrieve hourly forecast data from OpenWeather
- Visualize the next 24 hours of temperature data
- Specify custom latitude and longitude coordinates
- Default to Columbia, South Carolina
- Support Fahrenheit and Celsius
- Store API credentials using environment variables
- Validate geographic coordinates
- Handle network and API errors
- Convert forecast timestamps to the location's timezone
- Display forecasts interactively
- Export forecast plots to image files

---

## How It Works

```text
Command Line
     |
     v
Coordinates + Units
     |
     v
OpenWeather API
     |
     v
JSON Forecast Data
     |
     v
Hourly Data Processing
     |
     v
Timestamp + Temperature Extraction
     |
     v
Matplotlib Visualization
     |
     +----> Interactive Plot
     |
     +----> PNG Export
```

---

## Technologies

- Python 3
- Requests
- Matplotlib
- python-dateutil
- OpenWeather API

---

## Installation

Clone the repository:

```bash
git clone git@github.com:paulcervellero/weather-viz-python.git
cd weather-viz-python
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

---

## API Configuration

WeatherViz reads the OpenWeather API key from the environment variable:

```text
OPENWEATHER_API_KEY
```

On macOS or Linux:

```bash
export OPENWEATHER_API_KEY="your_api_key_here"
```

API credentials should never be stored directly in the source code or committed to the repository.

The OpenWeather API endpoint can optionally be overridden with:

```text
OPENWEATHER_API_URL
```

---

## Usage

### Default Location

Run:

```bash
python3 weather_viz.py
```

The default coordinates correspond to Columbia, South Carolina:

```text
Latitude:  34.0007
Longitude: -81.0348
```

### Custom Location

```bash
python3 weather_viz.py --lat 40.7128 --lon -74.0060
```

### Celsius

```bash
python3 weather_viz.py --units metric
```

### Save the Visualization

```bash
python3 weather_viz.py --output forecast.png
```

Options can also be combined:

```bash
python3 weather_viz.py \
  --lat 40.7128 \
  --lon -74.0060 \
  --units metric \
  --output forecast.png
```

Display all command-line options with:

```bash
python3 weather_viz.py --help
```

---

## Project Structure

```text
weather-viz-python/
├── .gitignore
├── README.md
├── requirements.txt
└── weather_viz.py
```

---

## Program Architecture

```text
main()
 |
 +-- parse_args()
 |
 +-- validate_coordinates()
 |
 +-- fetch_weather()
 |
 +-- extract_hourly_forecast()
 |
 +-- plot_hourly()
```

Each stage has a focused responsibility, separating configuration, API communication, forecast processing, and visualization.

---

## Error Handling

WeatherViz handles common failure conditions including:

- Missing API credentials
- Invalid coordinates
- Network connection failures
- Request timeouts
- Invalid API keys
- API rate limits
- HTTP request failures
- Invalid JSON responses
- Missing hourly forecast data

Errors are reported through the command line and return a non-zero exit status.

---

## Technical Concepts

This project demonstrates:

- REST API integration
- HTTP requests
- JSON processing
- Environment variables
- Command-line argument parsing
- Input validation
- Exception handling
- Unix timestamp conversion
- Timezone-aware datetime processing
- Time-series data processing
- Matplotlib visualization
- Modular Python program design

---

## Future Improvements

Potential extensions include:

- City-name geocoding
- Additional weather metrics
- Multi-day forecasts
- Precipitation visualization
- Automated tests
- CSV export
- Interactive visualizations
- Configurable forecast duration

---

## Author

Paul Cervellero

Computer Engineering  
University of South Carolina

Portfolio:  
https://paulcervellero.github.io
