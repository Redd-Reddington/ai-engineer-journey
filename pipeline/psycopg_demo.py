import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

with psycopg.connect(
    host=os.environ.get("PGHOST", "localhost"),
    port=os.environ.get("PGPORT", "5432"),
    dbname=os.environ["PGDATABASE"],
    user=os.environ["PGUSER"],
    password=os.environ["PGPASSWORD"],
) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT type, COUNT(*) FROM netflix_titles GROUP BY type")
        print(cur.fetchall())

        # %s is a placeholder: the value is passed separately, never pasted into the SQL
        cur.execute(
            "SELECT title, release_year FROM netflix_titles WHERE release_year = %s LIMIT 5",
            (2020,),
        )
        for row in cur.fetchall():
            print(row)