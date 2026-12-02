# asyncio allows multiple tasks to run concurrently
import asyncio

# Used to measure execution time
import time

# Modern HTTP client for making API requests
import httpx

# Pandas for data manipulation and analysis
import pandas as pd

# Reuse our PostgreSQL connection engine
from db import get_engine


# ==================================================
# WORLD BANK API ENDPOINT
# ==================================================
#
# {country}
#     GHA = Ghana
#
# {indicator}
#     GDP
#     Population
#     Unemployment
#     Inflation
#
BASE = "https://api.worldbank.org/v2/country/{country}/indicator/{indicator}"


# ==================================================
# INDICATORS TO FETCH
# ==================================================
#
# Dictionary Format:
#
# API Code : Friendly Column Name
#
INDICATORS = {

    # Gross Domestic Product
    "NY.GDP.MKTP.CD": "gdp_usd",

    # Total Population
    "SP.POP.TOTL": "population",

    # Unemployment Rate (%)
    "SL.UEM.TOTL.ZS": "unemployment_pct",

    # Inflation Rate (%)
    "FP.CPI.TOTL.ZG": "inflation_pct",

    # Mobile Phone Subscriptions
    "IT.CEL.SETS.P2": "mobile_subs_per_100",
}


# ==================================================
# FETCH ONE INDICATOR
# ==================================================
#
# Example:
#
# Country:
#     Ghana
#
# Indicator:
#     Population
#
# Returns:
#
# [
#     {
#         "year": 2023,
#         "indicator": "...",
#         "value": ...
#     }
# ]
#
async def fetch_indicator(client, country, code):

    params = {

        # JSON response
        "format": "json",

        # Rows per page
        "per_page": 100,

        # Years to retrieve
        "date": "2000:2025",
    }

    response = await client.get(
        BASE.format(
            country=country,
            indicator=code,
        ),
        params=params,
    )

    # Raise an error for failed requests
    response.raise_for_status()

    payload = response.json()

    # Sometimes the API returns an error message
    # instead of actual data.
    if len(payload) < 2 or payload[1] is None:

        raise ValueError(
            f"no data for {code}: {payload}"
        )

    # Convert API records into a cleaner structure
    return [

        {
            "year": int(r["date"]),
            "indicator": code,
            "value": r["value"],
        }

        for r in payload[1]
    ]


# ==================================================
# FETCH ALL INDICATORS CONCURRENTLY
# ==================================================
#
# Instead of:
#
# GDP
#     ↓
# Population
#     ↓
# Inflation
#     ↓
# Unemployment
#
# asyncio.gather()
# starts them all together.
#
async def fetch_all(country):

    async with httpx.AsyncClient(
        timeout=httpx.Timeout(15.0)
    ) as client:

        results = await asyncio.gather(

            *(
                fetch_indicator(
                    client,
                    country,
                    code,
                )
                for code in INDICATORS
            )
        )

    # Flatten:
    #
    # [
    #   [...],
    #   [...],
    #   [...]
    # ]
    #
    # becomes
    #
    # [...]
    #
    return [
        row
        for rows in results
        for row in rows
    ]


# ==================================================
# LONG FORMAT → WIDE FORMAT
# ==================================================
#
# Long Format:
#
# year | indicator | value
#
# 2023 | GDP       | ...
# 2023 | POP       | ...
#
#
# Wide Format:
#
# year | gdp | population | inflation
#
def to_dataframe(rows):

    # One row per year and indicator
    long_df = pd.DataFrame(rows)

    # Convert to analysis-friendly format
    wide_df = (

        long_df

        .pivot(
            index="year",
            columns="indicator",
            values="value",
        )

        .rename(
            columns=INDICATORS
        )

        .sort_index()
    )

    return wide_df


# ==================================================
# MAIN PROGRAM
# ==================================================
#
# Workflow:
#
# World Bank API
#        ↓
# Fetch Data
#        ↓
# Build DataFrame
#        ↓
# Analyze
#        ↓
# Load Into PostgreSQL
#
def main():

    start = time.perf_counter()

    rows = asyncio.run(
        fetch_all("GHA")
    )

    print("\n" + "=" * 40)
    print("API Fetch Complete")
    print("=" * 40)

    print(
        f"fetched {len(rows)} records "
        f"in {time.perf_counter() - start:.2f}s"
    )

    df = to_dataframe(rows)

    print("\n" + "=" * 40)
    print("DataFrame Shape")
    print("=" * 40)

    print(df.shape)

    print("\n" + "=" * 40)
    print("Column Data Types")
    print("=" * 40)

    print(df.dtypes)

    print("\n" + "=" * 40)
    print("Missing Values")
    print("=" * 40)

    print(df.isna().sum())

    print("\n" + "=" * 40)
    print("Latest 10 Years")
    print("=" * 40)

    print(df.tail(10))

    # Reset index so year becomes a normal column
    #
    # Then load into PostgreSQL.
    df.reset_index().to_sql(
        "worldbank_ghana",
        get_engine(),
        if_exists="replace",
        index=False,
    )

    print("\n" + "=" * 40)
    print("PostgreSQL Load Complete")
    print("=" * 40)

    print(
        "loaded worldbank_ghana into Postgres"
    )


# Run only when the script is executed directly
if __name__ == "__main__":
    main()