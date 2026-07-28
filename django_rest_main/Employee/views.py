from django.shortcuts import render,get_object_or_404
from django_filters import FilterSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.views import APIView

from .paginations import CustomPagination

from .models import BlogModel, CommentsModel, EmployeeModel
from rest_framework.response import Response
from .serializers import BlogSerializer, CommentSerializer, EmployeeSerializer
from rest_framework import status,mixins,generics,viewsets
from rest_framework.decorators import api_view
from .filters import FilterEmployee
# Create your views here.

# class EmployeeList(APIView):
#     def get(self,request):
#          employee=EmployeeModel.objects.all()
#         #  emp=list(employee.values())
#          emp_serializer=EmployeeSerializer(employee,many=True)

#          return Response(emp_serializer.data,status=status.HTTP_200_OK)
    

#     def post(self,request):
#          emp=EmployeeSerializer(data=request.data)
#          if emp.is_valid():
#               emp.save()
#               return Response(emp.data,status=status.HTTP_201_CREATED)
#          return Response(emp.errors,status=status.HTTP_400_BAD_REQUEST)
    

# class EmployeeDetails(APIView):
     
#      def getById(self,pk):
#          try:
#              emp=EmployeeModel.objects.get(pk=pk) 
#              return emp
#          except EmployeeModel.DoesNotExist:
#               return Response(status=status.HTTP_404_NOT_FOUND)
         
#      def get(self,request,pk):
#           emp=self.getById(pk)
#           emp_serializer= EmployeeSerializer(emp)  
#           return Response(emp_serializer.data,status=status.HTTP_200_OK)
     
#      def put(self,request,pk):
#                     emp=self.getById(pk)
#                     emp_serializer= EmployeeSerializer(emp,data=request.data) 
#                     if emp_serializer.is_valid():
#                          emp_serializer.save()
#                          return Response(emp_serializer.data,status=status.HTTP_200_OK)
#                     return Response(emp_serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#      def delete(self,request,pk):
#             emp=self.getById(pk)
#             emp.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
     
#MIXINS??????????????????????????????????????????????????????????????????????????????????????????????????????????????????
class EmployeeList(mixins.CreateModelMixin,mixins.ListModelMixin,generics.GenericAPIView):
       queryset=EmployeeModel.objects.all()
       serializer_class=EmployeeSerializer
       pagination_class=CustomPagination
       filterset_class=FilterEmployee
      #  filter_backends=[DjangoFilterBackend]
       filterset_fields=['name']

       def get(self,request):
             return self.list(request)

       def post(self,request):
             return self.create(request)

# class EmployeeDetails(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
#        queryset=EmployeeModel.objects.all()
#        serializer_class=EmployeeSerializer

#        def get(self,request,pk):
#           return self.retrieve(request,pk)
       
#        def put(self,request,pk):
#           return self.update(request,pk)

#        def delete(self,request,pk):
#           return self.destroy(request,pk)

#???????????????????????????????????????????????????????????????????????????????????

# GENERICS????????????????????????????????????????????????????????
# class EmployeeList(generics.ListCreateAPIView):
#       queryset=EmployeeModel.objects.all()
#       serializer_class=EmployeeSerializer

# class EmployeeDetails(generics.RetrieveUpdateDestroyAPIView):
#       queryset=EmployeeModel.objects.all()
#       serializer_class=EmployeeSerializer
#       lookup_field='pk'

#?????????????????????????????????????????????????????????????????????????

class EmployeeSet(viewsets.ViewSet):
     

      def list(self,request):
             querySet=EmployeeModel.objects.all()
             sericlaizer_class=EmployeeSerializer(querySet,many=True)
             return Response(sericlaizer_class.data,status=status.HTTP_200_OK)
    
      def create(self,request):
            serialize=EmployeeSerializer(data=request.data)
            if serialize.is_valid():
                  serialize.save()
                  return Response(serialize.data,status=status.HTTP_201_CREATED)
            
            return Response(serialize.errors,sttaus=status.HTTP_404_NOT_FOUND)
      
      def retrieve(self,request,pk=None):
                        employee=get_object_or_404(EmployeeModel,pk=pk)
                        serialize=EmployeeSerializer(employee)
                        return Response(serialize.data,status=status.HTTP_200_OK)

      def update(self,request,pk=None):
            employee=get_object_or_404(EmployeeModel,pk=pk)
            serialize=EmployeeSerializer(employee,data=request.data)
            if serialize.is_valid():
                   serialize.save()
                   return Response(serialize.data,status=status.HTTP_201_CREATED)
            
            return Response(serialize.errors,sttaus=status.HTTP_404_NOT_FOUND)
      
      def delete(self,request,pk=None):
                         employee=get_object_or_404(EmployeeModel,pk=pk)
                         employee.delete()
                         return Response(status=status.HTTP_404_NOT_FOUND)
      


class EmployeeModelViewSet(viewsets.ModelViewSet):
       queryset=EmployeeModel.objects.all()
       serializer_class=EmployeeSerializer
       pagination_class=CustomPagination


class BlogView(generics.ListCreateAPIView):
       queryset=BlogModel.objects.all()
       serializer_class=BlogSerializer
       pagination_class=CustomPagination

class CommentView(generics.ListCreateAPIView):
       queryset=CommentsModel.objects.all()
       serializer_class=CommentSerializer
                  
class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
       queryset=BlogModel.objects.all()
       serializer_class=BlogSerializer
       lookup_field='pk'

class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
       queryset=CommentsModel.objects.all()
       serializer_class=CommentSerializer
       lookup_field='pk'




@api_view(['GET', 'POST'])
def employeeFunction(request):

      if(request.method=="GET"):
            emp=EmployeeModel.objects.all()
            emp_serializer=EmployeeSerializer(emp,many=True)
            return Response(emp_serializer.data,status=status.HTTP_200_OK)

      if(request.method=="POST"):
            emp=EmployeeSerializer(data=request.data)
            if emp.is_valid():
                  emp.save()
                  return Response(emp.data,status=status.HTTP_201_CREATED)
            return Response(emp.errors,status=status.HTTP_400_BAD_REQUEST)
      
    
@api_view(['GET', 'PUT', 'DELETE'])
def EmployeeDetailsFunction(request,pk):
      try:
            emp=EmployeeModel.objects.get(pk=pk)
      except EmployeeModel.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND
                            )

      if request.method=="GET":
            emp=EmployeeSerializer(emp)
            return Response(emp.data,status=status.HTTP_200_OK)
      
      if request.method=="PUT":
            emp=EmployeeSerializer(emp,data=request.data)
            if emp.is_valid():
                  emp.save()
                  return Response(emp.data,status=status.HTTP_201_CREATED)
            
            return Response(emp.errors,status=status.HTTP_400_BAD_REQUEST)
      if request.method=="DELETE":
            
            emp.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)



