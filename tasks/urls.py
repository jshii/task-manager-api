from django.contrib import admin
from django.urls import include, path
from .views import *
urlpatterns = [
    path('tasks/',Task_list , name='task_list' ),
   
    
]
