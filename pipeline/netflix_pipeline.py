# Path helps build file paths that work on Windows, Mac, and Linux
from pathlib import Path

# Pandas is used for loading, cleaning, and transforming data
import pandas as pd

# text() lets us run raw SQL statements with SQLAlchemy
from sqlalchemy import text

# Import our reusable PostgreSQL connection function
from db import get_engine


# Path to the raw Netflix CSV dataset
#
# __file__
#     = pipeline/netflix_pipeline.py
#
# parent
#     = pipeline/
#
# parent.parent
#     = ai-engineer-journey/
#
# Final result:
#     ai-engineer-journey/pandas/netflix_titles.csv
RAW_CSV = Path(__file__).parent.parent / "pandas" / "netflix_titles.csv"

# PostgreSQL table name
TABLE = "netflix_titles"


# Final columns we want in PostgreSQL
#
# We are selecting only the cleaned, standardized columns
# and putting them in a specific order.
COLUMNS = [
    "show_id",
    "type",
    "title",
    "director",
    "cast_members",
    "country",
    "date_added",
    "release_year",
    "rating",
    "duration_value",
    "duration_unit",
    "listed_in",
    "description",
]


def extract(path):
    """
    EXTRACT STEP

    Read the raw Netflix CSV file
    into a Pandas DataFrame.
    """

    df = pd.read_csv(path)

    print(
        f"extract: "
        f"{df.shape[0]} rows, "
        f"{df.shape[1]} columns"
    )

    return df


def transform(df):
    """
    TRANSFORM STEP

    Clean and normalize the raw data
    before loading into PostgreSQL.
    """

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Some Netflix records incorrectly store
    # values like "74 min" inside rating
    #
    # Example:
    #
    # rating = "74 min"
    #
    # Move those values back to duration
    mask = df["rating"].str.contains(
        "min",
        na=False
    )

    df.loc[mask, "duration"] = df.loc[
        mask,
        "rating"
    ]

    df.loc[mask, "rating"] = None

    # Replace missing values
    # so we don't store nulls
    for col in [
        "director",
        "cast",
        "country",
        "rating",
    ]:
        df[col] = df[col].fillna("Unknown")

    # Convert date strings into real datetime values
    #
    # Example:
    # "September 9, 2019"
    #
    # becomes:
    # 2019-09-09
    #
    # errors="coerce"
    # converts bad dates to NaT instead of crashing
    df["date_added"] = pd.to_datetime(
        df["date_added"].str.strip(),
        format="%B %d, %Y",
        errors="coerce",
    )

    # Split duration into value and unit
    #
    # Example:
    # "90 min"
    #
    # becomes:
    # duration_value = 90
    # duration_unit = min
    parts = df["duration"].str.split(
        " ",
        expand=True
    )

    df["duration_value"] = pd.to_numeric(
        parts[0]
    ).astype("Int64")

    df["duration_unit"] = parts[1].replace(
        {"Season": "Seasons"}
    )

    # Rename column
    #
    # cast --> cast_members
    #
    # More descriptive and avoids using
    # a common reserved word.
    df = df.rename(
        columns={"cast": "cast_members"}
    )

    # Keep only our final columns
    # and put them in the correct order
    df = df[COLUMNS]

    print(
        f"transform: "
        f"{df.shape[0]} rows, "
        f"{df.shape[1]} columns"
    )

    return df


def validate(df):
    """
    VALIDATE STEP

    Check data quality before loading.
    """

    # Every Netflix title should
    # have a unique show_id
    if not df["show_id"].is_unique:
        raise ValueError(
            "show_id has duplicates"
        )

    # title should never be missing
    if df["title"].isna().any():
        raise ValueError(
            "title has missing values"
        )

    # release_year should never be missing
    if df["release_year"].isna().any():
        raise ValueError(
            "release_year has missing values"
        )

    # Only Movie and TV Show
    # should exist in the type column
    bad_types = set(df["type"]) - {
        "Movie",
        "TV Show",
    }

    if bad_types:
        raise ValueError(
            f"unexpected type values: {bad_types}"
        )

    print("validate:  all checks passed")

    # Report invalid dates
    if df["date_added"].isna().sum():

        print(
            f"Warning: "
            f"{df['date_added'].isna().sum()} "
            f"invalid dates"
        )


def load(df, engine):
    """
    LOAD STEP

    Insert cleaned data into PostgreSQL.
    """

    # Start a database transaction
    #
    # If anything fails, the entire load
    # rolls back automatically.
    with engine.begin() as conn:

        # Remove old rows
        conn.execute(
            text(
                f"TRUNCATE TABLE {TABLE}"
            )
        )

        # Insert new rows
        df.to_sql(
            TABLE,
            conn,
            if_exists="append",
            index=False,
            method="multi",
            chunksize=1000,
        )

        # Count rows after loading
        in_db = conn.execute(
            text(
                f"SELECT COUNT(*) "
                f"FROM {TABLE}"
            )
        ).scalar()

    # Verify the load succeeded
    if in_db != len(df):
        raise RuntimeError(
            f"expected {len(df)} rows "
            f"in the table, found {in_db}"
        )

    print(
        f"load: "
        f"{in_db} rows in {TABLE}"
    )


def main():
    """
    Main ETL workflow.

    Extract
        ↓
    Transform
        ↓
    Validate
        ↓
    Load
    """

    # Connect to PostgreSQL
    engine = get_engine()

    # Extract data from CSV
    df = extract(RAW_CSV)

    # Clean and transform data
    df = transform(df)

    # Check data quality
    validate(df)

    # Load into PostgreSQL
    load(df, engine)

    print("pipeline finished")


# Run only if this file is executed directly
if __name__ == "__main__":
    main()