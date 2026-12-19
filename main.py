from client import get_task, get_user_tasks
import requests

# task_id = input("Enter the task ID for which you need the data: ")

# try:
#     task = get_task(task_id)
#     print(task)
# except requests.exceptions.RequestException as error:
#     print(error)
    
tasks = get_user_tasks(5)

print(tasks)

