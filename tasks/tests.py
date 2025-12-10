from django.shortcuts import render

# مثال عرض لوحة التحكم
def dashboard(request):
    return render(request, 'tasks/dashboard.html')