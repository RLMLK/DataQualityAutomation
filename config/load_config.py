import yaml 
import logging

def load_db_config(path="config/db_config.yaml"):
    try : 
        with open(path , 'r') as f :
            config = yaml.safe_load(f)
            if config is None:
                raise ValueError("YAML file is empty or invalid")
            logging.info("Config loaded successfully")
            return config
    except Exception as e:
         logging.error(f"Failed to Config load YAML file: {e}", exc_info=True)
         raise