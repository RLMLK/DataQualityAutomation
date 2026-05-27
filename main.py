from database.db_connection import get_data_from_postgre
from data_quality.reporters import save_violations_to_db , save_violations_to_csv
from data_quality.validators import apply_rules
from config.load_config import load_db_config
from config.load_rules import load_rules_yaml
from config.load_relations import load_query_yaml
from automation.update_last_order_id import write_last_order_id
from automation.find_last_order_id import get_last_order_id
from mail_confirmation.violations_email_report import send_report_by_mail
from automation.save_run_time import save_time_run
import csv 
import logging

def main(): 

    logging.basicConfig(
        filename='app.log',               #main log file
        level=logging.INFO,               #capture INFO and above
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    config_db = load_db_config()
    config_rules = load_rules_yaml()
    config_query = load_query_yaml()
    last_id = get_last_order_id()

    #opening a csv file to save all the violations for all tables
    file_name_csv = "ecommerce_violations.csv"
    with open(file_name_csv , mode="w" , newline="" , encoding="utf-8") as file :
        writer = csv.writer(file , delimiter=";")
        writer.writerow([ "rule_name", "rule_type"  , "table_name" , "column_name" , "row_id" , "invalid_value" , "description"])
        #Iterate over each table to apply the rules
        for i , table_block in enumerate(config_rules):
            table_name = table_block['table']
            rules = table_block['rules']
            df=get_data_from_postgre(config_db,table_name, config_query , last_id ) 
            violations=apply_rules(df, rules)
            save_violations_to_db(config_db , violations, table_name)
            save_violations_to_csv(violations ,table_name , writer)
  
    send_report_by_mail(file_name_csv)

    write_last_order_id(config_db)
    save_time_run()

if __name__ == "__main__":

    main()           
