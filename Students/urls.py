from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("students/", views.StudentAPI.as_view(), name="student_api"),
    path("students/<int:id>/", views.StudentAPI.as_view(), name="student_api"),
]