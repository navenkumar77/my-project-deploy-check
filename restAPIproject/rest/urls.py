from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("Employee/",views.RestAPI.as_view(),name='res_emp_api'),
    path("Employee/<int:id>/",views.RestAPI.as_view(),name='res_emp_api'),
    path("task/",views.TaskAPI.as_view(),name='res_task_api'),
    path("task/<int:id>/",views.TaskAPI.as_view(),name='res_task_api'),
    path("task/<int:id>/",views.TaskAPIById.as_view(),name='res_task_api'),
    
]
