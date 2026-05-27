import yaml
import logging

def load_query_yaml(path="config/table_relations.yaml"):
    try:
        with open(path, 'r') as file:
                config = yaml.safe_load(file)
                if config is None : 
                     raise ValueError("YAML file is empty or invalid")
                logging.info("Table relations loaded successfully")
                return config
    except Exception as e:
         logging.error(f"Failed to load YAML file: {e}", exc_info=True)
         raise
    
def get_query_for_table(table_name, last_id, yaml_queries):
    for item in yaml_queries:
        if item["table"] == table_name:
            query_template = item["query"]
            return query_template.format(table=table_name, last_ID=last_id)
    raise ValueError(f"No query found for table: {table_name}")

