from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def Students(request):

    students=[{
        "id":1,"name":"Navin","age":20
    },{
        "id":2,"name":"Alice","age":22
    }]
    return HttpResponse(students)