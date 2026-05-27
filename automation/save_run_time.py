from datetime import datetime

def save_time_run():
    file_name = "automation/last_run_time.txt"

    now = datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M")

    with open(file_name , 'w') as file :
        file.write(str(timestamp))