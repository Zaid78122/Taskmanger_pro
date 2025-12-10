from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task, TaskAttachment
from .forms import TaskForm
from django.db.models import Q

@login_required
def dashboard(request):
    query = request.GET.get('q')
    status_filter = request.GET.get('status')
    
    tasks = Task.objects.filter(user=request.user)
    
    if query:
        tasks = tasks.filter(Q(title__icontains=query) | Q(description__icontains=query))
    if status_filter and status_filter != 'all':
        tasks = tasks.filter(status=status_filter)
        
    tasks = tasks.order_by('due_date')
    
    context = {
        'tasks': tasks,
        'total_tasks': tasks.count(),
        'pending_tasks': tasks.filter(status='pending').count(),
        'in_progress_tasks': tasks.filter(status='in_progress').count(),
        'done_tasks': tasks.filter(status='done').count(),
    }
    return render(request, 'dashboard.html', context)

@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST, request.FILES)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            
            # Get files from cleaned data
            files = form.cleaned_data.get('attachments')
            if files:
                for f in files:
                    TaskAttachment.objects.create(task=task, file=f)
                
            return redirect('dashboard')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'إنشاء مهمة'})

@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    return render(request, 'tasks/task_detail.html', {'task': task})

@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, request.FILES, instance=task)
        if form.is_valid():
            form.save()
            # Get files from cleaned data
            files = form.cleaned_data.get('attachments')
            if files:
                for f in files:
                    TaskAttachment.objects.create(task=task, file=f)
            return redirect('task_detail', pk=task.pk)
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'تحديث المهمة'})

@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('dashboard')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})
