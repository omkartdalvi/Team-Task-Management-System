from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Task
from .forms import TaskForm

def dashboard(request):
    tasks = Task.objects.all().order_by("-created_at")
    query = request.GET.get("q", "")
    status = request.GET.get("status", "")
    if query:
        tasks = tasks.filter(Q(title__icontains=query) | Q(assigned_to__icontains=query))
    if status:
        tasks = tasks.filter(status=status)
    all_tasks = Task.objects.all()
    context = {
        "tasks": tasks, "query": query, "selected_status": status,
        "total": all_tasks.count(), "pending": all_tasks.filter(status="Pending").count(),
        "progress": all_tasks.filter(status="In Progress").count(),
        "completed": all_tasks.filter(status="Completed").count(),
    }
    return render(request, "tasks/dashboard.html", context)

def task_create(request):
    form = TaskForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("dashboard")
    return render(request, "tasks/task_form.html", {"form": form, "heading": "Add New Task"})

def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)
    if form.is_valid():
        form.save()
        return redirect("dashboard")
    return render(request, "tasks/task_form.html", {"form": form, "heading": "Edit Task"})

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        return redirect("dashboard")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})

def task_complete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.status = "Completed" if task.status != "Completed" else "Pending"
    task.save()
    return redirect("dashboard")
