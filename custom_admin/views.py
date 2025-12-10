from django.shortcuts import render
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth import get_user_model
from tasks.models import Task, TaskAttachment
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta

User = get_user_model()

@user_passes_test(lambda u: u.is_staff)
def admin_dashboard(request):
    # Quick Stats
    total_users = User.objects.count()
    total_tasks = Task.objects.count()
    total_attachments = TaskAttachment.objects.count()
    
    # Task Status Counts
    pending_tasks = Task.objects.filter(status='pending').count()
    in_progress_tasks = Task.objects.filter(status='in_progress').count()
    done_tasks = Task.objects.filter(status='done').count()
    
    # Recent Activity (Last 30 days)
    last_month = timezone.now() - timedelta(days=30)
    new_tasks_month = Task.objects.filter(created_at__gte=last_month).count()
    
    context = {
        'total_users': total_users,
        'total_tasks': total_tasks,
        'total_attachments': total_attachments,
        'pending_tasks': pending_tasks,
        'in_progress_tasks': in_progress_tasks,
        'done_tasks': done_tasks,
        'new_tasks_month': new_tasks_month,
    }
    return render(request, 'custom_admin/home.html', context)
