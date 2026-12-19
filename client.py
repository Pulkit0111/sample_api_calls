import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def get_task(task_id: int) -> dict:
    response = requests.get(f"{BASE_URL}/todos/{task_id}", timeout=10)
    response.raise_for_status()
    return response.json()

def get_user_tasks(user_id: int) -> list[dict]:
    response = requests.get(f"{BASE_URL}/todos", params = {"userId": user_id})
    return response.json()