import logging
import pandas as pd
from sqlalchemy import text

log = logging.getLogger("etl.load")

CREATE_TABLE_SQL = """
    CREATE TABLE IF NOT EXISTS {table} (
        id         SERIAL PRIMARY KEY,
        name       VARCHAR(100),
        email      VARCHAR(100) UNIQUE,
        age        INTEGER,
        city       VARCHAR(100),
        salary     NUMERIC(15, 2),
        loaded_at  TIMESTAMP DEFAULT NOW()
    )
"""

def load(df, engine, table, if_exists="replace"):
    #buat tabel kalo belum ada
    with engine.connect() as conn:
        conn.execute(text(CREATE_TABLE_SQL.format(table=table)))
        conn.commit()

    log.info(f"loading {len(df)} baris ke tabel '{table}' (mode: {if_exists})...")

    df.to_sql(
        name=table,
        con=engine,
        if_exists=if_exists, # "replace" = hapus & buat ulang, "append" = tambah
        index=False,
        method="multi",
        chunksize=500,
    )

    log.info(f"Berhasil load {len(df)} baris ke '{table}'")
