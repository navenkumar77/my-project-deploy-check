
from django.urls import path;
from . import views;

urlpatterns=[
    path("students/",views.students_list,name='students'),
        path("students/<int:pk>/",views.students_details,name='students_detail')

]