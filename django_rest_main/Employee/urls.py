"""
URL configuration for django_rest_main project.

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

from posixpath import basename

from django.contrib import admin
from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
# router.register('employeeV',views.EmployeeSet,basename='employeeset')
router.register('employeeV',views.EmployeeModelViewSet,basename='employeesetu')


urlpatterns = [
   path("employee/",views.EmployeeList.as_view(),name='Employee_list'),
#       path("employee/<int:pk>/",views.EmployeeDetails.as_view(),name='Employee_details'),
    #   path("employeeList/<int:pk>/",views.EmployeeDetailsFunction,name='Employee_details_function'),
    #      path("employeeList/",views.employeeFunction,name='Employee_list_function'),
         path('',include(router.urls)),
         path('blog/',views.BlogView.as_view(),name='blog'),
         path('comments/',views.CommentView.as_view(),name='commetn'),

         path('blog/<int:pk>/',views.BlogDetailView.as_view(),name='blogDetail'),
         path('comments/<int:pk>/',views.CommentDetailView.as_view(),name='commetnDetail')
]
