
from .models import BlogNestSer, EmployeeModel,CommentNestSer
from rest_framework import serializers

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model=EmployeeModel
        fields='__all__'

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model=CommentNestSer
        fields='__all__'

class BlogSerializer(serializers.ModelSerializer):
    comments=CommentSerializer(many=True,read_only=True)
    class Meta:
        model=BlogNestSer
        fields='__all__'

