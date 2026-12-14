"""Reproduce the Netflix analysis from the raw CSV.

Usage (from the repo root, with the virtual environment active):
    python pandas/reproduce.py              # clean the data, run the notebook, write an HTML report
    python pandas/reproduce.py --with-db    # also load the cleaned data into PostgreSQL first
"""
import argparse
import subprocess
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
ROOT = HERE.parent

RAW_CSV = HERE / "netflix_titles.csv"
CLEAN_CSV = HERE / "netflix_clean.csv"
CLEAN_SCRIPT = HERE / "clean_netflix.py"
PIPELINE_SCRIPT = ROOT / "pipeline" / "netflix_pipeline.py"
NOTEBOOK = HERE / "netflix_main_analysis.ipynb"
REPORT = HERE / "netflix_report.html"

KAGGLE_URL = "https://www.kaggle.com/datasets/shivamb/netflix-shows"
EXPECTED_COLUMNS = [
    "show_id", "type", "title", "director", "cast_members", "country",
    "date_added", "release_year", "rating", "duration_value",
    "duration_unit", "listed_in", "description",
]


def step(message):
    print(f"\n==> {message}")


def run(command):
    result = subprocess.run([str(part) for part in command], cwd=ROOT)
    if result.returncode != 0:
        sys.exit(f"Step failed: {' '.join(str(part) for part in command)}")


def check_raw_data():
    step("Checking the raw data")
    if not RAW_CSV.exists():
        sys.exit(
            f"Missing {RAW_CSV}.\n"
            f"Download netflix_titles.csv from {KAGGLE_URL} and place it there."
        )
    print(f"found {RAW_CSV.name}")


def clean_data():
    step("Cleaning the data")
    run([sys.executable, CLEAN_SCRIPT])


def check_clean_data():
    step("Checking the cleaned data")
    df = pd.read_csv(CLEAN_CSV)
    missing = set(EXPECTED_COLUMNS) - set(df.columns)
    assert not missing, f"missing columns: {missing}"
    assert df["show_id"].is_unique, "show_id has duplicates"
    assert df["title"].notna().all(), "title has missing values"
    assert set(df["type"]) <= {"Movie", "TV Show"}, "unexpected type values"
    print(f"ok: {len(df)} rows, {len(df.columns)} columns")


def load_database():
    step("Loading the cleaned data into PostgreSQL")
    run([sys.executable, PIPELINE_SCRIPT])


def run_notebook():
    step("Running the notebook and writing the HTML report")
    run([
        sys.executable, "-m", "jupyter", "nbconvert",
        "--to", "html", "--execute",
        "--ExecutePreprocessor.timeout=300",
        "--output", REPORT.name,
        "--output-dir", HERE,
        NOTEBOOK,
    ])
    print(f"report: {REPORT}")


def main():
    parser = argparse.ArgumentParser(description="Reproduce the Netflix analysis.")
    parser.add_argument("--with-db", action="store_true", help="also load PostgreSQL")
    args = parser.parse_args()

    check_raw_data()
    clean_data()
    check_clean_data()
    if args.with_db:
        load_database()
    run_notebook()
    step("Done")


if __name__ == "__main__":
    main()