import pandas as pd
from sqlalchemy import text

from db import get_engine

engine = get_engine()

# a query straight into a DataFrame
type_counts = pd.read_sql(
    "SELECT type, COUNT(*) AS total_titles FROM netflix_titles GROUP BY type",
    engine,
)
print(type_counts)

# a query with a parameter
recent = pd.read_sql(
    text("SELECT title, release_year FROM netflix_titles WHERE release_year >= :year LIMIT 5"),
    engine,
    params={"year": 2018},
)
print(recent)

# run one of your analysis queries and keep working in pandas
per_year = pd.read_sql(
    """
    SELECT EXTRACT(YEAR FROM date_added)::int AS year_added, COUNT(*) AS total_titles
    FROM netflix_titles
    WHERE date_added IS NOT NULL
    GROUP BY year_added
    ORDER BY year_added
    """,
    engine,
)
print(per_year.head())
print(per_year.dtypes)