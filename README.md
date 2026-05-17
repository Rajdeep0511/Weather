
A simple Python application for fetching and displaying current weather information for various Indian cities using the OpenWeatherMap API.

## Features

- **city.py**: Fetches and displays raw weather data in JSON format for a given city.
- **weather.py**: A GUI Weather App using `tkinter` to display:
  - Weather condition (Climate)
  - Description
  - Temperature (°C)
  - Atmospheric Pressure (hPa)
- City selection with autocomplete dropdown for popular Indian cities.
- Graceful handling and display of errors/invalid cities.

---

## Tech Stack

- **Python 3**
- **Libraries**:
  - `tkinter` (GUI)
  - `requests` (HTTP requests to the weather API)
  - `ttk` from `tkinter` (for styled dropdowns/comboboxes)
- **API**: [OpenWeatherMap](https://openweathermap.org/)

---

## How to Run

### Prerequisites

- Python 3.x installed on your system.
- Required libraries (install via pip if not already present):

  ```bash
  pip install requests
  ```

### 1. Command-line weather fetcher (`city.py`)

The script `city.py` fetches and prints weather data for a given city.
Modify the variable `city_name` in the script before running:

```python
city_name = "Mumbai"  # Replace with your city
```

Then run:

```bash
python city.py
```

It will output the weather data as a JSON object.

### 2. Weather GUI app (`weather.py`)

The script `weather.py` provides a GUI for users to select a city and view weather data.

To run:

```bash
python weather.py
```

- Select a city from the dropdown (or start typing to filter/correct typo).
- Click the "DONE" button.
- Weather condition, description, temperature, and pressure will be displayed.

---

## Customization

- To add/remove cities, update the `list_cities` array in `weather.py`.
- To use your own OpenWeatherMap API key, replace the value of `api_key` variable in both scripts.

---
