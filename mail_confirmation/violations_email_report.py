import csv
from mail_confirmation.email_sender import send_email
from datetime import datetime

# Sends an email report after each data quality check, showing if violations were found
def send_report_by_mail(csv_path):

    now = datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M")

    subject = f"Violations report for [{timestamp}]"

    with open(csv_path, "r") as f:
        reader = csv.reader(f)
        rows = list(reader)

    # Count violations (excluding header row)
    violation_count=len(rows)-1

    if violation_count > 0:  

        body=f"""Data quality check ran on {timestamp}.
Found {violation_count} violations in you data. 

See the table for full details"""
        

    else:
        body=f"""Data quality check ran on {timestamp}.
No violations was found."""

    send_email(subject , body )

