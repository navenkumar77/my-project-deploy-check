"""
URL configuration for M_yproject_june_ened_Revision project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from .views import EmployeeView,EmployeeDetailView,Employeegeneric,EmployeeDetailgeneric,EmployeeViewsetOne,EmployeeModelViewsetOne,BlogNest,CommentNest
from django.urls import path,include
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register('employee',EmployeeViewsetOne,basename='employee')
router.register('employeeModel',EmployeeModelViewsetOne,basename='employeeMpode')

urlpatterns = [
    path('',EmployeeView.as_view(),name='employee'),
    path('<int:pk>/',EmployeeDetailView.as_view(),name='employeeDetail'),
    path('gen/',Employeegeneric.as_view(),name='employeeDetailgeneric'),
    path("gen/<int:pk>/",EmployeeDetailgeneric.as_view(),name='employeegenviewdet'),
    path('',include(router.urls)),
    path('blog/',BlogNest.as_view(),name='blog'),
    path('comment/',CommentNest.as_view(),name='comment')
    
]


