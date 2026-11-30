import pandas as pd
from sqlalchemy import text

from db import get_engine

engine = get_engine()

df = pd.DataFrame({"rating": ["TV-MA", "PG"], "audience": ["Adults", "Family"]})

# if_exists: "fail" (default), "replace" (drop and recreate) or "append"
df.to_sql("scratch_demo", engine, if_exists="replace", index=False)
print(pd.read_sql("SELECT * FROM scratch_demo", engine))

with engine.begin() as conn:
    conn.execute(text("DROP TABLE scratch_demo"))