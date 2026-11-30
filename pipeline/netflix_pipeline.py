from pathlib import Path

import pandas as pd
from sqlalchemy import text

from db import get_engine

RAW_CSV = Path(__file__).parent.parent / "pandas" / "netflix_titles.csv"
TABLE = "netflix_titles"

COLUMNS = [
    "show_id", "type", "title", "director", "cast_members", "country",
    "date_added", "release_year", "rating", "duration_value",
    "duration_unit", "listed_in", "description",
]


def extract(path):
    df = pd.read_csv(path)
    print(f"extract:   {df.shape[0]} rows, {df.shape[1]} columns")
    return df


def transform(df):
    df = df.drop_duplicates()

    # a few rows have a duration like "74 min" stored in rating
    mask = df["rating"].str.contains("min", na=False)
    df.loc[mask, "duration"] = df.loc[mask, "rating"]
    df.loc[mask, "rating"] = None

    for col in ["director", "cast", "country", "rating"]:
        df[col] = df[col].fillna("Unknown")

    df["date_added"] = pd.to_datetime(
        df["date_added"].str.strip(),
        format="%B %d, %Y",
        errors="coerce",
    )

    parts = df["duration"].str.split(" ", expand=True)
    df["duration_value"] = pd.to_numeric(parts[0]).astype("Int64")
    df["duration_unit"] = parts[1].replace({"Season": "Seasons"})

    df = df.rename(columns={"cast": "cast_members"})
    df = df[COLUMNS]
    print(f"transform: {df.shape[0]} rows, {df.shape[1]} columns")
    return df


def validate(df):
    if not df["show_id"].is_unique:
        raise ValueError("show_id has duplicates")
    if df["title"].isna().any():
        raise ValueError("title has missing values")
    if df["release_year"].isna().any():
        raise ValueError("release_year has missing values")
    bad_types = set(df["type"]) - {"Movie", "TV Show"}
    if bad_types:
        raise ValueError(f"unexpected type values: {bad_types}")
    print("validate:  all checks passed")
    if df["date_added"].isna().sum():
        print(
            f"Warning: "
            f"{df['date_added'].isna().sum()} invalid dates"
        )


def load(df, engine):
    # one transaction: if anything fails, the old data is still there
    with engine.begin() as conn:
        conn.execute(text(f"TRUNCATE TABLE {TABLE}"))
        df.to_sql(TABLE, conn, if_exists="append", index=False,
                  method="multi", chunksize=1000)
        in_db = conn.execute(text(f"SELECT COUNT(*) FROM {TABLE}")).scalar()

    if in_db != len(df):
        raise RuntimeError(f"expected {len(df)} rows in the table, found {in_db}")
    print(f"load:      {in_db} rows in {TABLE}")


def main():
    engine = get_engine()
    df = extract(RAW_CSV)
    df = transform(df)
    validate(df)
    load(df, engine)
    print("pipeline finished")


if __name__ == "__main__":
    main()