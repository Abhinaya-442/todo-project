


from django.http import HttpResponse
from django.shortcuts import render,get_object_or_404,redirect
from todo.models import Todo

def home(request):
    tasks=Todo.objects.filter(is_completed=False)
    completed_task=Todo.objects.filter(is_completed=True)
    print(tasks)
    context={
        'tasks':tasks,
        'completed_task':completed_task
    }
    return render(request,'todo-html/home-todo.html',context)
def mark_done(request,id):

    task =get_object_or_404(Todo,id=id) 
    task.is_completed =True
    task.save()


    return redirect('home')

def delete_task(request,id):
    task=get_object_or_404(Todo,id=id)
    # if request.method=='POST':
    task.delete()

    return redirect('home')

def edit_task(request,id):
        task=get_object_or_404(Todo,id=id)
        if request.method=='POST':
            new_task=request.POST.get('task')

            if new_task:
                task.task=new_task
                task.save()
            return redirect('home')
        return render(request,'todo-html/edit_task.html',{'task':task})
       