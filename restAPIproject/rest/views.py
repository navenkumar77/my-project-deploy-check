from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Employee,Task
from .Serializers import Task_Serializer

class RestAPI(APIView):

    def post(self,request):
        print(request.data)
        emp=Employee(name=request.data["name"],age=request.data.get("age"),gender=request.data["gender"])
        emp.save()

        



        return Response("Post request received")
    
    def get(self,request):
        emp=Employee.objects.all()
        dict_emp=[];
        for e in emp:
            dict_emp.append({
                "id":e.id,
                "name":e.name,
                "age":e.age,
                "gender":e.gender
            })
        print(emp,"employee get")

        return Response(dict_emp)
    
    def patch(self,request,id):
        emp=Employee.objects.filter(id=id)
        emp_update=emp.update(name=request.data.get("name"),age=request.data.get("age"),gender       =request.data       .get("gender"))
        print(emp_update,"employee update")

        return Response("Employee updated successfully")
    
    def delete(self,request,id):
        emp=Employee.objects.filter(id=id)
        emp.delete()
        return Response("Employee deleted successfully")
# Create your views here.

class TaskAPI(APIView):
    def post(self,request):
          task=Task_Serializer(data=request.data,many=True)
          if task.is_valid():
                task.save()
                return Response("Task created successfully")
          else:
               return Response(task.errors)
          
    
    def get(self,request,id=None):
         if id==None:
           task_new=Task.objects.all()
           task=Task_Serializer(task_new,many=True)
           return Response(task.data)
         
         else:
              task=Task.objects.get(id=id)
              task_new=Task_Serializer(task)
              return Response(task_new.data)
              
    

class TaskAPIById(APIView):
     def get(self,request,id):
          task=Task.objects.get(id=id)
          task_new=Task_Serializer(task)
          return Response(task_new.data)
     
     def patch(self,request,id):
          task=Task.objects.get(id=id)
          task_update=Task_Serializer(task,data=request.data,partial=True)
          if task_update.is_valid():
               task_update.save()
               return Response("Task updated successfully")
          else:
               return Response(task_update.errors)

     def put(self,request,id):
          task=Task.objects.get(id=id)
          task_update=Task_Serializer(task,data=request.data,partial=True)
          if task_update.is_valid():
               task_update.save()
               return Response("Task updated successfully")
          else:
               return Response(task_update.errors)
          
     
     def delete(self,request,id):
            task=Task.objects.get(id=id)
            task.delete()
            return Response("Task deleted successfully")
