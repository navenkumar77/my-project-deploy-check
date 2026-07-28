from turtle import st

from django.shortcuts import render
from django.http import JsonResponse

from students.models import Students
from .serialize import StudentsSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view

# Create your views here.

@api_view(["GET","POST"])
def students_list(request):
    # students={
    #     "id":1,"name":"Navin","age":20
    # }
    if request.method=="GET":
          students=Students.objects.all()
          student_serialize=StudentsSerializer(students,many=True)
     # students_list=list(students.values())

    # return JsonResponse(students_list,safe=False
    #                     )

          return Response(student_serialize.data,status=status.HTTP_200_OK)

    elif request.method=="POST":
         student_serialize=StudentsSerializer(data=request.data)
         if student_serialize.is_valid():
              student_serialize.save()
              return Response(student_serialize.data,status=status.HTTP_201_CREATED)
         print(student_serialize.errors)
         return Response(student_serialize.errors,status=status.HTTP_400_BAD_REQUEST)
    
@api_view(["GET","PUT","DELETE"])
def students_details(request,pk):
     try:
          student=Students.objects.get(pk=pk)
     except Students.DoesNotExist:
          return Response(status=status.HTTP_404_NOT_FOUND)
     
     if request.method=="GET":
          student_serial=StudentsSerializer(student)
          return Response(student_serial.data,status=status.HTTP_200_OK)
     
     elif request.method=="PUT":
          student_serialize=StudentsSerializer(student, data=request.data)
          if student_serialize.is_valid():
                 student_serialize.save()
                 return Response(student_serialize.data,status=status.HTTP_200_OK)
          
          return Response(student_serialize.errors,status=status.HTTP_400_BAD_REQUEST)
     
     elif request.method=="DELETE":
            student.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)