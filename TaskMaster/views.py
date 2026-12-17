from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from datetime import date
from .models import Task
from .forms import TaskForm


def task_list(request):
    search_query = request.GET.get('search', '')
    filter_status = request.GET.get('filter', 'all')
    sort_by = request.GET.get('sort', 'created')
    
    tasks = Task.objects.all()
    
    # Search
    if search_query:
        tasks = tasks.filter(title__icontains=search_query)
    
    # Filter
    if filter_status == 'active':
        tasks = tasks.filter(completed=False)
    elif filter_status == 'completed':
        tasks = tasks.filter(completed=True)
    
    # Sort
    if sort_by == 'priority':
        priority_order = {'high': 0, 'medium': 1, 'low': 2}
        tasks = sorted(tasks, key=lambda t: priority_order.get(t.priority, 1))
    elif sort_by == 'due_date':
        tasks = tasks.order_by('due_date', 'completed', '-created_at')
    else:  # created
        tasks = tasks.order_by('completed', '-created_at')
    
    # Calculate stats
    total_tasks = Task.objects.count()
    completed_tasks = Task.objects.filter(completed=True).count()
    
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm()
    
    return render(request, "TaskMaster/to.html", {
        "tasks": tasks,
        "form": form,
        "search_query": search_query,
        "filter_status": filter_status,
        "sort_by": sort_by,
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "today": date.today(),
    })


def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm(instance=task)
    return render(request, "TaskMaster/to2.html", {"form": form, "task": task})


def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        return redirect("task_list")
    return render(request, "TaskMaster/task_confirm_delete.html", {"task": task})


def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect("task_list")
