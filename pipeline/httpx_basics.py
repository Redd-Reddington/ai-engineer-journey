# asyncio provides async functionality in Python
import asyncio

# Used to measure execution times
import time

# Modern HTTP client for Python
#
# Can make:
# - regular (sync) requests
# - async requests
import httpx


# ==================================================
# WORLD BANK API SETTINGS
# ==================================================
#
# {country} is a placeholder that will be replaced
# with a country code such as:
#
# GHA = Ghana
# NGA = Nigeria
# KEN = Kenya
# ZAF = South Africa
# EGY = Egypt
#
URL = "https://api.worldbank.org/v2/country/{country}/indicator/SP.POP.TOTL"

# Ask for JSON format and only 5 records
PARAMS = {
    "format": "json",
    "per_page": 5
}


# ==================================================
# SYNCHRONOUS HTTP REQUEST
# ==================================================
#
# This uses regular httpx.get().
#
# The program waits until the request finishes
# before continuing.
#
def sync_demo():

    response = httpx.get(
        URL.format(country="GHA"),
        params=PARAMS,
        timeout=10
    )

    print("\n" + "=" * 40)
    print("Sync Request Demo")
    print("=" * 40)

    # HTTP status code
    #
    # 200 = success
    print(
        response.status_code,
        response.headers["content-type"]
    )

    # Convert JSON response into Python objects
    payload = response.json()

    # World Bank API returns:
    #
    # [
    #     metadata,
    #     records
    # ]
    #
    print(type(payload), len(payload))

    # Metadata / paging information
    print("\nPaging Information")

    print(payload[0])

    # First actual data record
    print("\nFirst Data Record")

    print(payload[1][0])


# ==================================================
# ASYNC REQUEST FUNCTION
# ==================================================
#
# Fetch population data for one country.
#
# Example:
#
# GHA
# NGA
# KEN
#
# Returns:
#
# country
# latest year
# latest population
#
async def fetch_population(client, country):

    response = await client.get(
        URL.format(country=country),
        params=PARAMS
    )

    # Raise an error if request failed
    response.raise_for_status()

    rows = response.json()[1]

    # Find the newest record that has
    # an actual population value
    latest = next(
        r for r in rows
        if r["value"] is not None
    )

    return (
        country,
        latest["date"],
        latest["value"]
    )


# ==================================================
# SEQUENTIAL VS CONCURRENT COMPARISON
# ==================================================
#
# Compare:
#
# 1. One request at a time
# 2. All requests together
#
async def compare(countries):

    async with httpx.AsyncClient(
        timeout=10
    ) as client:

        # ------------------------------------------
        # Sequential
        # ------------------------------------------
        #
        # Each country waits for the previous one.
        #
        start = time.perf_counter()

        for country in countries:

            await fetch_population(
                client,
                country
            )

        print("\n" + "=" * 40)
        print("Sequential Requests")
        print("=" * 40)

        print(
            f"sequential: "
            f"{time.perf_counter() - start:.2f}s"
        )

        # ------------------------------------------
        # Concurrent
        # ------------------------------------------
        #
        # All requests start together.
        #
        start = time.perf_counter()

        results = await asyncio.gather(

            *(
                fetch_population(client, c)
                for c in countries
            )
        )

        print("\n" + "=" * 40)
        print("Concurrent Requests")
        print("=" * 40)

        print(
            f"gather: "
            f"{time.perf_counter() - start:.2f}s"
        )

        print("\nPopulation Results")

        for row in results:
            print(row)


# ==================================================
# RUN DEMOS
# ==================================================

print("\n" + "=" * 40)
print("World Bank API Demo")
print("=" * 40)

sync_demo()

print("\n" + "=" * 40)
print("Async Comparison Demo")
print("=" * 40)

asyncio.run(
    compare(
        [
            "GHA",
            "NGA",
            "KEN",
            "ZAF",
            "EGY"
        ]
    )
)