import pandas as pd
from data_quality.validators import apply_rules 

def test_rule_type_range():
    df = pd.DataFrame({'age':[15, 25, 35]})
    rules = [
        {"type": "range", "column": "age", "min": 20, "max":30, "description":"Age must be between 20 and 30"}
    ]

    violations=apply_rules(df , rules)
    assert len(violations) == 2
    assert violations[0]['value'] == 15
    assert violations[1]['value'] == 35

def test_rule_type_not_null():
    df = pd.DataFrame({'name': ['Alice', None, 'Bob']})
    rules = [
        {"type": "not_null", "column": "name",  "description":"Name cannot be null"}
    ]

    violations = apply_rules(df , rules)
    assert len(violations) == 1
    assert violations[0]['value'] is None


def test_rule_type_expression():
    df = pd.DataFrame({'contact_title':['Sales Manager' , 'Owner' , 'HR']})
    rules = [
        {"type":"expression" ,"expression" : "contact_title.str.contains('Owner') or contact_title.str.contains('Sales')","column":"contact_title", "description" : "contact title should be a Salesperson or the Owner"}
    ]

    violations = apply_rules(df , rules)
    assert len(violations) == 1
    assert violations[0]['value'] == "HR"

def test_rule_type_conditional():
    df = pd.DataFrame({'price': [10, 50, 20, 40] , 'discount':[20, None , None , 15]})
    rules = [
        {"type" : "conditional" , "condition" : "price > 30" , "then": "discount.notnull()" , "description" : "Price should be higher than 30" }
    ]
    violations = apply_rules(df , rules)
    assert len(violations) == 1
    assert violations[0]['value'] is None


def test_rule_type_regex_email():
    df = pd.DataFrame({'email': ['malak@gmail.com' , 'mlk@gmailcom' , 'rml.gmail.com']})
    rules = [
        {
            "type" : "regex" ,
            "column": "email",
            "pattern" : r'^[\w\.-]+@[\w\.-]+\.\w+$', 
            "description" : "Invalid email format" }
    ]

    violations = apply_rules(df, rules)
    assert len(violations) == 2
    assert violations[0]['value'] == 'mlk@gmailcom'
    assert violations[1]['value'] == 'rml.gmail.com'



def test_rule_type_regex_phone():
    df = pd.DataFrame({'phone': ['123' , '+212 num' , '+212612345678']})

    pattern = r'^(\+?\d{1,4}[-.\s]?)?(\(?\d{1,4}\)?[-.\s]?)?[\d\-.\s]{5,}$'

    rules = [
        {"type" : "regex" ,"column":"phone", "pattern" : pattern , "description" : "Invalid phone format" }
    ]

    violations = apply_rules(df, rules)
    assert len(violations) == 2
    assert violations[0]['value'] == '123'
    assert violations[1]['value'] == '+212 num'


def test_rule_type_in_list() : 
    df= pd.DataFrame({'contact_title':['Sales Manager' , 'Owner' , 'HR' , 'manager' , 'CEO']})

    rules = [
        {"type" : "in-list" ,"column":"contact_title", "list" : ['Owner' , 'HR'] , "description" : "Invalid phone format" }
    ]
    violations = apply_rules(df , rules)
    assert len(violations) == 3
    assert violations[0]['value'] == "Sales Manager"
    assert violations[1]['value'] == "manager"
    assert violations[2]['value'] == "CEO"
