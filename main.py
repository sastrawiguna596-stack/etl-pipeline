import os
import sys

from pandas.io.common import file_exists

from config import  setup_logging, get_engine, DATA_DIR
from extract import extract_csv
from transform import transform
from load import load

log = setup_logging()

def run_etl(filename="customers.csv", table="customers", file_exists="replace"):
    filepath = os.path.join(DATA_DIR, filename)

    try:
        raw_df      = extract_csv(filepath)
        clean_df    = transform(raw_df)

        print("\n=== Preview Data Bersih ===")
        print(clean_df.to_string(index=False))
        print()

        engine = get_engine()
        load(clean_df, engine=engine, table=table, if_exists="replace")

        log.info("ETL pipeline selesai:")

    except FileNotFoundError as e:
        log.error(f"file tidak ditemukan {e}")
        sys.exit(1)
    except EnvironmentError as e:
        log.error(f"Konfigurasi .env bermasalah: {e}")
        sys.exit(1)
    except Exception as e:
        log.error(f"ETL gagal: {e}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    run_etl()
