from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import StudentModel
from .serializers import StudentSerializer
# Create your views here.
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view

@api_view(["GET","POST"])
def StudentsView(request):
    if request.method =="GET":
       student=StudentModel.objects.all()
       stud_serial=StudentSerializer(student,many=True)
       return Response(stud_serial.data,status=status.HTTP_200_OK)
    
    if request.method =="POST":
        student=StudentSerializer(data=request.data)
        if student.is_valid():
            student.save()
            return Response(student.data,status=status.HTTP_201_CREATED)

    return Response(student.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET","PUT","DELETE"])
def StudentsViewPK(request,pk):
    try:
               student=StudentModel.objects.get(pk=pk)
    except student.DoesNotExist:
                return Response(status=status.HTTP_400_BAD_REQUEST)



    if request.method =="GET":
       stud_serial=StudentSerializer(student)
       return Response(stud_serial.data,status=status.HTTP_200_OK)
    
    if request.method =="PUT":
        student=StudentSerializer(student,data=request.data)
        if student.is_valid():
            student.save()
            return Response(student.data,status=status.HTTP_201_CREATED)
        return Response(student.errors,status=status.HTTP_400_BAD_REQUEST)

    if request.method =="DELETE":
         student.delete()
         return Response(status=status.HTTP_204_NO_CONTENT)
   
