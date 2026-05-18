import os
import logging
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    )
    return logging.getLogger("etl")

def get_engine():
    host        = os.getenv("DB_HOST", "localhost")
    port        = os.getenv("DB_PORT", "5432")
    name        = os.getenv("DB_NAME", "etl_database")
    user        = os.getenv("DB_USER", "postgres")
    password    = os.getenv("DB_PASSWORD", "SastRa112.")

    url = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{name}"
    return create_engine(url)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
