from django.contrib import admin
from django.urls import include, path
from .views import *
urlpatterns = [
    path('tasks/',Task_list , name='task_list' ),
    path('tasks/<int:pk>/',task_details , name='task_details' ),
    path('tasks/delete/<int:pk>/',task_delete , name='task_delete' ),
   
    
]
