# Pandas is used to work with DataFrames
import pandas as pd

# text() allows parameterized SQL queries
# when using SQLAlchemy
from sqlalchemy import text

# Import our reusable PostgreSQL connection engine
from db import get_engine


# Create a connection engine
#
# This engine is used by:
# - pd.read_sql()
# - df.to_sql()
# - SQLAlchemy queries
engine = get_engine()


# ==================================================
# EXAMPLE 1
# SQL Query → DataFrame
# ==================================================
#
# Run a SQL query and load the result
# directly into a Pandas DataFrame.
#
# SQL Result:
#
# type      total_titles
# ----------------------
# Movie     6131
# TV Show   2676
#
# becomes:
#
# A Pandas DataFrame
#
type_counts = pd.read_sql(
    """
    SELECT
        type,
        COUNT(*) AS total_titles
    FROM netflix_titles
    GROUP BY type
    """,
    engine,
)

print("\n" + "=" * 40)
print("Titles by Type")
print("=" * 40)

print(type_counts)


# ==================================================
# EXAMPLE 2
# SQL Query With Parameters
# ==================================================
#
# :year is a named placeholder.
#
# The real value comes from:
#
# params={"year": 2018}
#
# SQLAlchemy safely inserts the value.
#
# Similar to:
#
# WHERE release_year >= 2018
#
recent = pd.read_sql(
    text(
        """
        SELECT
            title,
            release_year
        FROM netflix_titles
        WHERE release_year >= :year
        LIMIT 5
        """
    ),
    engine,
    params={"year": 2018},
)

print("\n" + "=" * 40)
print("Titles Released Since 2018")
print("=" * 40)

print(recent)


# ==================================================
# EXAMPLE 3
# SQL + Pandas Together
# ==================================================
#
# Let PostgreSQL do the aggregation.
#
# Then let Pandas continue the analysis.
#
# SQL computes:
#
# year_added | total_titles
#
# 2008       | 2
# 2009       | 3
# 2010       | 8
# ...
#
per_year = pd.read_sql(
    """
    SELECT
        EXTRACT(YEAR FROM date_added)::int
            AS year_added,

        COUNT(*) AS total_titles

    FROM netflix_titles

    WHERE date_added IS NOT NULL

    GROUP BY year_added

    ORDER BY year_added
    """,
    engine,
)

# Display first 5 rows
print("\n" + "=" * 40)
print("Titles Added Per Year")
print("=" * 40)

print(per_year.head())


# Display data types
#
# Example:
#
# year_added      int64
# total_titles    int64
#
print("\n" + "=" * 40)
print("Data Types")
print("=" * 40)

print(per_year.dtypes)