# Used to read environment variables from .env
import os

# Psycopg is the PostgreSQL driver for Python
# It lets Python connect directly to PostgreSQL
import psycopg

# Loads variables from the .env file
from dotenv import load_dotenv


# Load .env variables into os.environ
#
# Example:
# PGUSER=postgres
# PGPASSWORD=secret
# PGDATABASE=netflixdb
load_dotenv()


# Connect to PostgreSQL
#
# The connection details come from .env
#
# with ... as conn:
# automatically closes the connection
# when the block finishes
with psycopg.connect(

    # Database server address
    host=os.environ.get(
        "PGHOST",
        "localhost"
    ),

    # PostgreSQL port
    # Default = 5432
    port=os.environ.get(
        "PGPORT",
        "5432"
    ),

    # Database name
    dbname=os.environ["PGDATABASE"],

    # PostgreSQL username
    user=os.environ["PGUSER"],

    # PostgreSQL password
    password=os.environ["PGPASSWORD"],

) as conn:

    # Create a cursor
    #
    # Connection = database connection
    # Cursor = SQL command runner
    with conn.cursor() as cur:

        # ==================================================
        # QUERY 1
        # Count Movies vs TV Shows
        # ==================================================

        cur.execute(
            """
            SELECT
                type,
                COUNT(*)
            FROM netflix_titles
            GROUP BY type
            """
        )

        print("\n" + "=" * 40)
        print("Movies vs TV Shows")
        print("=" * 40)

        print(cur.fetchall())

        # ==================================================
        # QUERY 2
        # Titles Released In 2020
        # ==================================================
        #
        # %s is a placeholder.
        #
        # The value is supplied separately.
        # This prevents SQL injection.
        cur.execute(
            """
            SELECT
                title,
                release_year
            FROM netflix_titles
            WHERE release_year = %s
            LIMIT 5
            """,
            (2020,),
        )

        print("\n" + "=" * 40)
        print("Sample Titles From 2020")
        print("=" * 40)

        # fetchall() returns all rows
        for row in cur.fetchall():
            print(row)
