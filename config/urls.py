from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from tasks.views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('', dashboard, name='dashboard'),
    path('tasks/', include('tasks.urls')),
    path('custom-admin/', include('custom_admin.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
