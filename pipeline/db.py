# Used to read environment variables from the .env file
import os

# Loads variables from .env into os.environ
from dotenv import load_dotenv

# Creates a SQLAlchemy database engine
from sqlalchemy import create_engine

# Helps build a database connection URL safely
from sqlalchemy.engine import URL


# Load variables from .env
# Example:
# PGUSER=postgres
# PGPASSWORD=secret
# PGDATABASE=netflixdb
load_dotenv()


def get_engine():
    """
    Create and return a SQLAlchemy engine.

    The engine is the object that Python uses
    to communicate with PostgreSQL.
    """

    # Build the PostgreSQL connection URL
    url = URL.create(
        "postgresql+psycopg",

        # Database username from .env
        username=os.environ["PGUSER"],

        # Database password from .env
        password=os.environ["PGPASSWORD"],

        # Database server location
        # Use localhost if PGHOST isn't set
        host=os.environ.get("PGHOST", "localhost"),

        # Database port
        # PostgreSQL default port is 5432
        port=int(os.environ.get("PGPORT", "5432")),

        # Database name
        database=os.environ["PGDATABASE"],
    )

    # Create a reusable connection engine
    # This engine will be used by:
    # - pd.read_sql()
    # - df.to_sql()
    # - SQLAlchemy queries
    return create_engine(url)