from django.http import HttpResponse
from django.shortcuts import render,redirect,get_object_or_404

from .models import Todo

# Create your views here.
def addTask(request):
    task=request.POST['task']
    print(task)
    Todo.objects.create(task=task)


    return redirect('home')

       