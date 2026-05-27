import pandas as pd
import logging

def apply_rules(df, rules):

    violations = []

    for rule in rules:
        rule_type = rule['type']
        column = rule.get('column', None)
        rule_name = rule.get('name', 'Unnamed Rule')
        description = rule.get('description', '')
        bad_rows = pd.DataFrame()
        
        try :

            if rule_type == "not_null":
                if column and column in df.columns:
                     bad_rows = df[df[column].isnull()]
                else :
                    logging.warning(f"Invalid or missing column '{column}' in rule: {rule_type}")
                
                   
            elif rule_type == "expression":
                expr = rule.get('expression')
                if expr:
                    bad_rows = df.query(f"not ({expr})")
                else :
                    logging.warning(f"Missing expression in rule: {rule_name}")
                    continue
                 
            elif rule_type == 'range':
                if column and column in df.columns:
                    if 'min' in rule:
                        bad_rows = pd.concat([bad_rows, df[df[column] < rule['min']]])
                    if 'max' in rule:
                        bad_rows = pd.concat([bad_rows, df[df[column] > rule['max']]])
                else : 
                    logging.warning(f"Invalid or missing column '{column}' in rule: {rule_type}")
                    

            elif rule_type == 'conditional':
                cond = df.query(rule['condition'])
                then = rule.get('then')
                if not then:
                    logging.warning("what to check from the conditon is not defined (probably from the YAML file)")
                    continue

                bad_rows = cond[cond.eval(f"not ({rule['then']})")]
                
            elif rule_type == 'regex':
                pattern = rule.get("pattern")
                if column and pattern and column in df.columns:
                    mask = ~df[column].astype(str).str.match(pattern)
                    bad_rows = df[mask]
                else:
                    logging.warning(f"Missing pattern or invalid column in rule: {rule_name}")
                    continue

            elif rule_type == 'in-list':
                allowed_values  = rule.get("list", [])
                column = rule.get("column")
                if allowed_values and ( column in df.columns):
                    bad_rows = df[~df[column].isin(allowed_values )]
                else: 
                    logging.warning(f"Missing list or invalid coulumn in rule: {rule_name}")
                    continue

            else:
                logging.warning(f"Unknown rule type: {rule_type}")
                
            logging.info(f"Found {len(bad_rows)} violations for rule: {rule_name}")

            for _, row in bad_rows.iterrows():
                violations.append({
                    'rule_name': rule_name,
                    'rule_type': rule_type,
                    'column': column,
                    'value': row[column] if column else None,
                    'row_data': row.to_dict(),
                    'description':description
                })

        except Exception as e :
                logging.error(f"Error Applying rule '{rule_name}' : {str(e)}", exc_info=True)
    return violations