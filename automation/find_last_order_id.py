def get_last_order_id():
    file_name = "automation/last_order_id.txt"
    try:
        with open(file_name , 'r') as file :
            last_id = file.read()
            return last_id
    except:
        return 0