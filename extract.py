import os
import logging
import pandas as pd

log = logging.getLogger("etl.extract")

def extract_csv(filepath: str) -> pd.DataFrame:
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"FIle tidak di temukan: {filepath}")

    log.info(f"membaca file: {filepath}")
    df = pd.read_csv(filepath)

    if df.empty:
        raise ValueError(f"file kosong: {filepath}")

    log.info(f"berhasil extract {len(df)} baris, {len(df.columns)} kolom")
    return df