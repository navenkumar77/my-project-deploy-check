from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Book    

from .serialisers import BookSerializer

class BookModelViewSet(ModelViewSet):
    queryset=Book.objects.all()
    serializer_class=BookSerializer

# Create your views here.
