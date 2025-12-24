from django.shortcuts import render , get_object_or_404 , redirect
from .models import Task
from .forms import TaskForm
from django.contrib.auth.decorators import login_required
from django.db import models


@login_required
def task_list(request):
    high = Task.objects.filter(user=request.user , priority='high').order_by('-created_at')
    medium = Task.objects.filter(user=request.user , priority='medium').order_by('-created_at')
    low = Task.objects.filter(user=request.user , priority='low').order_by('-created_at')
    return render(request , 'tasks/task_list.html' , {
        'high':high,
        'medium':medium,
        'low':low,
    })

@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task-list')
    else:
        form = TaskForm()
    return render(request , 'tasks/task_form.html' , {'form':form})

@login_required
def task_edit(request , pk ):
    task = get_object_or_404(Task , pk=pk , user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST , instance=task)
        if form.is_valid():
            form.save()
            return redirect('task-list')
    else:
        form = TaskForm(instance=task)
    return render(request , 'tasks/task_form.html' , {'form':form})

@login_required
def task_delete(request , pk):
    task = get_object_or_404(Task , pk=pk , user=request.user)
    if request.method=='POST':
        task.delete()
        return redirect('task-list')
    return render(request , 'tasks/task_confirm_delete.html' , {'task':task})

@login_required
def task_toggle(request , pk):
    task = get_object_or_404(Task , pk=pk , user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('task-list')

    
    
