from django.urls import path
from .views import *

urlpatterns = [
    path('', user_list, name='user_list'),
    path('user/<str:uuid>/', user_detail, name='user_detail'),
]
