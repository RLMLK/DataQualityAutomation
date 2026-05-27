# Data Quality Automation – Python & PostgreSQL

This project automates data quality checks and data cleaning for a PostgreSQL database using Python and dynamic business rules defined in YAML format.

---

## Why Data Quality Matters

Before analyzing or using data, it must be clean, consistent, and accurate. Poor data quality leads to misleading insights, broken AI models, and bad business decisions — "garbage in, garbage out".

Here are some key criteria for high-quality data:
- **Complete** – no missing critical values
- **Accurate** – reflects reality and matches the source
- **Consistent** – no conflicting data across systems
- **Timely** – up-to-date and relevant
- **Unique** – no duplicate entries
- **Valid** – fits expected formats, ranges, and types

---

## What This Project Does

- Connects to a PostgreSQL database and extracts operational data
- Loads **dynamic business rules** from YAML files
- Validates data (`null`, `range`, `regex`, etc.)
- Logs violations to PostgreSQL + CSV
- Sends automated email alerts summarizing violations
- Tracks the last processed ID to enable incremental validation, ensuring only new  data is checked
- Can be scheduled to run automatically using Windows Task Scheduler (or cron on Linux and macOS).

---

## Dataset

This project uses the [Northwind PostgreSQL dataset](https://github.com/pthom/northwind_psql), which simulates a small e-commerce system.

To use your own dataset:
- Update `config/rules.yaml` with your business rules
- Modify `config/tables_relation.yaml` with your table queries
- Extend `data_quality/validators.py` for custom rule types if they are not already handled in the function.

---

## Project Structure 

```bash
Data_Quality_Automation/
├── main.py                             # Main execution script
├── requirements.txt
├── .env                                # Local credentials (not committed)

├── config/ 
│   ├── db_config.yaml                  # Database connection
│   ├── rules.yaml                      # Data quality rules
│   ├── tables_relation.yaml            # Custom query for each table
│   ├── load_config.py
│   ├── load_rules.py
│   └── load_relations.py

├── database/ 
│   └── db_connection.py                #Database connection and queries

├── data_quality/
│   ├── validators.py                   # Rule validation
│   └── reporters.py                    # Violation reporting

├── automation/
│   ├── find_last_order_id.py
│   ├── update_last_order_id.py
│   ├── save_run_time.py
│   ├── last_order_id.txt               # Tracks last processed order ID
│   └── last_run_time.txt               # Tracks last run timestamp

└── mail_confirmation/                  # Email reporting
    ├── email_sender.py  
    └── violations_email_report.py

```
## Rule Types Supported
The system supports several types of data quality rules:

- **Not Null:** Checks for null values in specified columns
- **Expression:** Validates data against logical expressions
- **Range:** Ensures values fall within specified min/max ranges
- **Conditional:** Applies checks only when certain conditions are met
- **Regex:** Matches column against regular expressions 
- **In-list:** Checks if column values belong to a specified list of allowed values 

## Sample Rule Config (`config/rules.yaml`)

```yaml
- table: orders
  rules:
    - name: not_null_order_date
      type: not_null
      description: "Order date should not be null"
      column: order_date

    - name: shipped_after_ordered
      type: expression
      description: "The shipping date should be after the ordered date"
      expression: "shipped_date > order_date"
```

## Running the Project Locally

1. **Clone the repository**  
2. **Install dependencies**:

```bash
pip install -r requirements.txt
```
3. **Set up the `.env` file** with your credentials 

```bash
#Database
DB_PASSWORD=your_postgresql_password

# Email
EMAIL_USER=your_email_sender
EMAIL_PASS=your_app_specific_password
TO_EMAIL=your_receiver_email
```
4. **Edit `config/db_config.yaml` with your PostgreSQL connection details**:

```yaml
host: localhost  # or your database host
database: your_database_name
user: your_username
```
5. **Run manually from `main.py` or automate via Task Scheduler**

## Example Output
After each run, the system will:

- Insert all newly detected violations into the PostgreSQL `dq_violation` table.
- Export these new violations to a CSV file (`ecommerce_violations.csv`), containing only the violations detected during the current run.
- Send an email alert with summary.
- Update last run time and processed ID for incremental checks.
