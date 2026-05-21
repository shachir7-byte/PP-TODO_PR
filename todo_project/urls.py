from django.contrib import admin
from django.urls import path
from tasks.views import task_api, index

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index),
    path('api/tasks/', task_api),
]