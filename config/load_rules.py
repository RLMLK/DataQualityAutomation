import yaml
import logging

def load_rules_yaml(path="config/rules.yaml"):
    try:
        with open(path, 'r') as file:
                config = yaml.safe_load(file)
                if config is None:
                     raise ValueError("YAML file is empty or invalid")
                logging.info("Rules loaded successfully")
                return config
        
    except Exception as e:
         logging.error(f"Failed to load YAML file: {e}", exc_info=True)
         raise