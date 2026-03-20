import requests
from sqa_prueba_app.models import RandomUser

API_URL = "https://randomuser.me/api/?page=3&results=10&seed=abc"

def get_all_users():
    response = requests.get(API_URL)
    if response.status_code == 200:
        data = response.json()
        return data.get('results', [])
    return []

def get_user_by_uuid(uuid):
    users = get_all_users()
    for user in users:
        if user['login']['uuid'] == uuid:
            return user
    return None