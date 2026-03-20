import requests
from django.shortcuts import render

BASE_API_URL = "https://randomuser.me/api/?results=10&seed=abc"

def user_list(request):
    page = request.GET.get('page', 1)
    
    api_url = f"{BASE_API_URL}&page={page}"
    
    response = requests.get(api_url)
    data = response.json()
    users = data.get('results', [])
    
    return render(request, 'users/home.html', {
        'users': users, 
        'current_page': int(page),
        'next_page': int(page) + 1,
        'prev_page': int(page) - 1 if int(page) > 1 else None
    })

def user_detail(request, uuid):
    page = request.GET.get('page', 1)
    api_url = f"{BASE_API_URL}&page={page}"
    
    response = requests.get(api_url)
    data = response.json()
    users = data.get('results', [])
    
    user = next((u for u in users if u['login']['uuid'] == uuid), None)
    
    return render(request, 'users/user_detail.html', {'user': user, 'page': page})