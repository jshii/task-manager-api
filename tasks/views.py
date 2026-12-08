from django.shortcuts import render , get_object_or_404
from rest_framework.decorators import api_view 
from rest_framework.response import Response
from .models import Task 
from .serializers import TaskSerializer
# Create your views here.
@api_view(['GET','POST'])
def Task_list(request):
    tasks = Task.objects.all()

    if request.method == 'GET':
        serializer =TaskSerializer(tasks ,many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer =TaskSerializer(data=request.data)


        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=201)

        return Response(serializer.errors , status=400)
@api_view(['PUT','PATCH','GET'])
def task_details(request , pk):
    task =get_object_or_404(Task , pk =pk)
    if request.method == 'GET':
        serializer=TaskSerializer(task)
        return Response(serializer.data , status=200)
    serializer = TaskSerializer(task ,data=request.data , partial=request.method == 'PATCH')
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return  Response(serializer.errors , status=400)

@api_view(['DELETE'])
def task_delete(request , pk):
    task = get_object_or_404(Task , pk=pk)
    task.delete()
    return Response({"message":'delete done '},status=200)

