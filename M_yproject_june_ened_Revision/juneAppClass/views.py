from django.http import Http404
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status,mixins,generics,viewsets


from .serializers import EmployeeSerializer,BlogSerializer,CommentSerializer
from .models import EmployeeModel,BlogNestSer,CommentNestSer
# Create your views here.

class EmployeeView(APIView):
    def get(self,request):
        emp=EmployeeModel.objects.all()
        emp_serial=EmployeeSerializer(emp,many=True)
        return Response(emp_serial.data,status=status.HTTP_200_OK)
    
    def post(self,request):
        emp=EmployeeSerializer(data=request.data)
        if emp.is_valid():
            emp.save()
            return Response(emp.data,status=status.HTTP_201_CREATED)
        return Response(emp.errors,status=status.HTTP_400_BAD_REQUEST)
    
class EmployeeDetailView(APIView):
         def get_obj(self,pk):
                try:
                     return EmployeeModel.objects.get(pk=pk)
                except  EmployeeModel.DoesNotExist:
                     return Http404
                
         def get(self,request,pk):
              
            emp_ser=self.get_obj(pk)
            emp=EmployeeSerializer(emp_ser)
            return Response(emp.data,status=status.HTTP_200_OK)
         
         def put(self,request,pk):
                emp_ser=self.get_obj(pk)
                emp=EmployeeSerializer(emp_ser,data=request.data)
                if emp.is_valid():
                      emp.save()
                      return Response(emp.data,status=status.HTTP_201_CREATED)
                return Response(emp.errors,status=status.HTTP_400_BAD_REQUEST)
         
         def delete(self,request,pk):
              emp_ser=self.get_obj(pk=pk)
              emp_ser.delete()
              return Response(status=status.HTTP_400_BAD_REQUEST)
                     
class EmployeeMixin(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
     queryset=EmployeeModel.objects.all()
     serializer_class=EmployeeSerializer
     def get(self,request):
          self.list(request)
     def post(self,request):
          self.create(request)
              

class EmployeeDetailMixin(mixins.RetrieveModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
     queryset=EmployeeModel.objects.all()
     serializer_class=EmployeeSerializer
     def put(self,request,pk):
          self.retrieve(request,pk)
     def delete(self,request,pk):
          self.update(request,pk)


class Employeegeneric(generics.ListCreateAPIView):
     queryset=EmployeeModel.objects.all()
     serializer_class=EmployeeSerializer

class EmployeeDetailgeneric(generics.RetrieveUpdateDestroyAPIView):
     queryset=EmployeeModel.objects.all()
     serializer_class=EmployeeSerializer


class EmployeeViewsetOne(viewsets.ViewSet):
     
       

        def list(self,request):
                  queryset=EmployeeModel.objects.all()
                  emp_seril=EmployeeSerializer(queryset,many=True)
                  return Response(emp_seril.data,status=status.HTTP_200_OK)
        def create(self,request):
              emp=EmployeeSerializer(data=request.data)
              if emp.is_valid():
                    emp.save()
                    return Response(emp.data,status=status.HTTP_201_CREATED)
              return Response(emp.errors,status=status.HTTP_400_BAD_REQUEST)
        
        def retrieve(self,request,pk):
              emp=EmployeeModel.objects.get(pk)
              emp_ser=EmployeeSerializer(emp)
              return Response(emp_ser.data,status=status.HTTP_200_OK)

        
        def update(self,request,pk):
                emp=EmployeeModel.objects.get(pk)
                emp_ser=EmployeeSerializer(emp,data=request.data)
                if emp_ser.is_valid():
                        emp_ser.save()
                        return Response(emp_ser.data,status=status.HTTP_302_FOUND)
                return Response(emp_ser.errors,status=status.HTTP_401_UNAUTHORIZED)
        def delete(self,request,pk):
                emp=EmployeeModel.objects.get(pk)
                emp.delete()
                return Response(status=status.HTTP_204_NO_CONTENT)


class EmployeeModelViewsetOne(viewsets.ModelViewSet):
      queryset=EmployeeModel.objects.all()
      serializer_class=EmployeeSerializer


class BlogNest(generics.ListCreateAPIView):
      queryset=BlogNestSer.objects.all()
      serializer_class=BlogSerializer
      
class CommentNest(generics.ListCreateAPIView):
      queryset=CommentNestSer.objects.all()
      serializer_class=CommentSerializer
      
      