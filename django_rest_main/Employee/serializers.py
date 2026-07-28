from tokenize import Comment

from rest_framework import serializers
from .models import BlogModel, CommentsModel, EmployeeModel


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model=EmployeeModel
        fields="__all__"



class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model=CommentsModel
        fields="__all__"

class BlogSerializer(serializers.ModelSerializer):
    comments=CommentSerializer(many=True,read_only=True)
    class Meta:
        model=BlogModel
        fields="__all__"
