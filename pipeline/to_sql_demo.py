# Pandas is used to create and work with DataFrames
import pandas as pd

# text() lets us execute raw SQL statements
from sqlalchemy import text

# Import our reusable PostgreSQL engine
from db import get_engine


# ==================================================
# CONNECT TO POSTGRESQL
# ==================================================
#
# Create a SQLAlchemy engine that will be used
# to send data to PostgreSQL.
#
engine = get_engine()


# ==================================================
# CREATE A SAMPLE DATAFRAME
# ==================================================
#
# Normally data comes from:
# - CSV files
# - Excel files
# - APIs
#
# Here we create a tiny DataFrame manually
# for learning purposes.
#
df = pd.DataFrame(
    {
        "rating": ["TV-MA", "PG"],
        "audience": ["Adults", "Family"]
    }
)


print("\n" + "=" * 40)
print("Original DataFrame")
print("=" * 40)

print(df)


# ==================================================
# WRITE DATAFRAME TO POSTGRESQL
# ==================================================
#
# df.to_sql()
#
# Sends DataFrame rows into a PostgreSQL table.
#
# if_exists options:
#
# fail
#     Throw an error if table exists
#
# replace
#     Delete old table and create new one
#
# append
#     Add rows to existing table
#
df.to_sql(
    "scratch_demo",
    engine,
    if_exists="replace",
    index=False
)


print("\n" + "=" * 40)
print("Data Written To PostgreSQL")
print("=" * 40)


# ==================================================
# READ TABLE BACK FROM POSTGRESQL
# ==================================================
#
# Verify that data was actually stored
# in the database.
#
# PostgreSQL
#      ↓
# SELECT
#      ↓
# DataFrame
#
print("\n" + "=" * 40)
print("Verify Data In PostgreSQL")
print("=" * 40)

print(
    pd.read_sql(
        "SELECT * FROM scratch_demo",
        engine
    )
)


# ==================================================
# CLEAN UP
# ==================================================
#
# Delete the practice table when finished.
#
# engine.begin()
# starts a transaction.
#
with engine.begin() as conn:

    conn.execute(
        text(
            "DROP TABLE scratch_demo"
        )
    )


print("\n" + "=" * 40)
print("Cleanup Complete")
print("=" * 40)

print("scratch_demo table dropped")