import pandas as pd 
import logging
import os
from sqlalchemy import create_engine

from config.load_relations import get_query_for_table
from dotenv import load_dotenv

load_dotenv()  #Load the .env file into the environment variables to get the the DB password.
DB_PASSWORD = os.getenv("DB_PASSWORD")

def get_data_from_postgre(config: dict, table: str , query_table: dict, last_ID ) -> pd.DataFrame:

    query = get_query_for_table(table, last_ID, query_table)
    
    try:
        # Create the SQLAlchemy engine
        engine = create_engine(
            f"postgresql+psycopg2://{config['user']}:{DB_PASSWORD}@{config['host']}/{config['database']}"
        )
        logging.info("Successfully connected to the PostgreSQL database using SQLAlchemy.")
    except Exception as e:
        logging.error(f"Database connection failed: {e}", exc_info=True)
        raise

    try:
        df = pd.read_sql_query(query, engine)
        logging.info(f"Data read successfully from table {table}, {len(df)} rows.")
    except Exception as e:
        logging.error(f"Failed to read data from table {table}: {e}", exc_info=True)
        raise

    return df