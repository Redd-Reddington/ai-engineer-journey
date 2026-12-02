# asyncio allows async functions to run
import asyncio

# Modern HTTP client for API requests
import httpx

# Pandas for working with tabular data
import pandas as pd


# ==================================================
# FETCH WEATHER DATA
# ==================================================
#
# Open-Meteo API
#
# Location:
#     Accra, Ghana
#
# Latitude:
#     5.56
#
# Longitude:
#     -0.20
#
# Data:
#     - temperature
#     - precipitation
#
# Forecast:
#     next 3 days
#
async def fetch_weather():

    params = {

        # Accra coordinates
        "latitude": 5.56,
        "longitude": -0.20,

        # Weather variables to return
        "hourly": (
            "temperature_2m,"
            "precipitation"
        ),

        # Use local Ghana time
        "timezone": "Africa/Accra",

        # Number of forecast days
        "forecast_days": 3,
    }

    # Create an async HTTP client
    async with httpx.AsyncClient(
        timeout=15
    ) as client:

        response = await client.get(

            # Weather API endpoint
            "https://api.open-meteo.com/v1/forecast",

            # Query parameters
            params=params
        )

        # Raise an error if the request fails
        response.raise_for_status()

        # Convert JSON response into Python objects
        return response.json()


# ==================================================
# CALL THE API
# ==================================================
#
# asyncio.run()
# starts the async weather request.
#
data = asyncio.run(
    fetch_weather()
)


# ==================================================
# INSPECT THE JSON STRUCTURE
# ==================================================
#
# Before working with an API response,
# always inspect the structure.
#
# Example:
#
# dict_keys([
#     'latitude',
#     'longitude',
#     'generationtime_ms',
#     'hourly_units',
#     'hourly'
# ])
#
print("\n" + "=" * 40)
print("API Response Keys")
print("=" * 40)

print(data.keys())


# ==================================================
# CREATE DATAFRAME
# ==================================================
#
# data["hourly"] contains:
#
# {
#     "time": [...],
#     "temperature_2m": [...],
#     "precipitation": [...]
# }
#
# Pandas converts this into rows and columns.
#
df = pd.DataFrame(
    data["hourly"]
)


# ==================================================
# CONVERT TIME COLUMN
# ==================================================
#
# Convert text timestamps into real datetime values.
#
# Example:
#
# Before:
#     2026-11-30T13:00
#
# After:
#     2026-11-30 13:00:00
#
df["time"] = pd.to_datetime(
    df["time"]
)


# ==================================================
# DISPLAY DATA
# ==================================================
#
# Show the first 5 rows.
#
print("\n" + "=" * 40)
print("Weather Data")
print("=" * 40)

print(df.head())