import psycopg2
import logging
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()  # Load the .env file into the environment variables
DB_PASSWORD = os.getenv("DB_PASSWORD")

def save_violations_to_db(config: dict , violations, table_name):

    # Connect to the PostgreSQL database
    try :
        conn = psycopg2.connect(
            host=config["host"],
            database=config["database"],
            user=config["user"],
            password=DB_PASSWORD
        )
        logging.info("Succesfully connected to PostgreSQL to insert violations.")
    except Exception as e :
        logging.error(f"Database connection failed to insert violations: {e}", exc_info= True)
        raise

    cur = conn.cursor()
    query = """INSERT INTO dq_violations ( 
    rule_name, rule_type  , table_name , column_name , row_id , invalid_value , description
    )VALUES (%s, %s, %s, %s, %s, %s , %s)
    """

    #Insert each violation into the dq_violations table
    for v in violations:
        cur.execute(query, (
            v.get('rule_name'),
            v.get('rule_type'),
            table_name,
            v.get('column'),
            str(v.get('row_data').get('order_id', '')),  # adapte selon clé PK
            str(v.get('value')),
            v.get('description')
        ))

    conn.commit()
    cur.close()
    conn.close()


def save_violations_to_csv(violations ,table_name, writer):
    # Write violations to a CSV file for the given table
    for v in violations :
        try :
            primary_key = next((key for key in v.get('row_data').keys() if "id" in key.lower()), None)
            writer.writerow([
            v.get('rule_name'),
            v.get('rule_type'),
            table_name,
            v.get('column'),
            v.get('row_data').get(primary_key, '') if primary_key else '',
            str(v.get('value')),
            v.get('description')
            ])
        except Exception as e :
            logging.error(f"Failed to write violations row for table {table_name} : {e}")