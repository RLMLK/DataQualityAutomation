import pandas as pd 
import logging
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

def write_last_order_id(config: dict):
    file_name = "automation/last_order_id.txt"
    load_dotenv()  #Load the .env file into the environment variables to get the the DB password.
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    try:
        # Create the SQLAlchemy engine
        engine = create_engine(
            f"postgresql+psycopg2://{config['user']}:{DB_PASSWORD}@{config['host']}/{config['database']}"
        )
        logging.info("Successfully connected to the PostgreSQL database using SQLAlchemy.")
    except Exception as e:
        logging.error(f"Database connection failed: {e}", exc_info=True)
        raise

    query = f"SELECT MAX(order_id) AS max_id FROM orders ;"
    
    try:
        df = pd.read_sql_query(query, engine)
        last_id = df['max_id'].iloc[0] 
        logging.info(f"Last id was successfully selected")
    except Exception as e:
        logging.error(f"Failed to read data : {e}", exc_info=True)
        raise

    with open(file_name , 'w') as file :
        file.write(str(last_id))