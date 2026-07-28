from django.contrib import admin
from django.urls import path
from juneApp import views

urlpatterns = [
    path("student/", views.StudentsView,name='Students'),
    path("student/<int:pk>/", views.StudentsViewPK,name='Students'),

]
