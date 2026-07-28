from django.shortcuts import render
from .models import Person
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Person


class StudentAPI(APIView):

    def get(self, request):
        students=Person.objects.all()

        student_list=[]

        for s in students:
            student_list.append({
                "id": s.id,
                "name": s.name,
                "age": s.age,
                "email": s.email,
                "weight": s.weight,
                "is_student": s.is_student,
                "date_of_birth": s.date_of_birth,
                "created_at": s.created_at,
                "feedback": s.feedback
            })
        return Response(student_list)
    
    def post(self,request):
        print(request.data)
        new_var=Person(name=request.data["name"],age=request.data.get("age"),email=request.data.get("email"),weight=request.data.get("weight"),is_student=request.data.get("is_student"),date_of_birth=request.data.get("date_of_birth"),feedback=request.data.get("feedback"))
        new_var.save()
        return Response("Student added successfully")
    
    def patch(self,request,id):
        student_data=Person.objects.filter(id=id)
        print(id,"id of student to update")
        print(request.data,"data to update")
        student_data.update(name=request.data.get("name"),age=request.data.get("age"),email=request.data.get("email"),weight=request.data.get("weight"),is_student=request.data.get("is_student"),date_of_birth=request.data.get("date_of_birth"),feedback=request.data.get("feedback"))
        print('student to update',student_data)



        return Response("Student updated successfully")
    
    def delete(self,request,id):
        student_data=Person.objects.filter(id=id)
        print(id,"id of student to delete")
        student_data.delete()
        return Response("Student deleted successfully")




# Create your views here.
