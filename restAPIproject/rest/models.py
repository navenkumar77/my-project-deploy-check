from django.db import models

class Employee(models.Model):
    name=models.CharField(max_length=20)
    age=models.IntegerField(default=18)
    gender=models.CharField(max_length=12)

class Task(models.Model):
    task_name=models.CharField(max_length=100)
    description=models.TextField()
    


# Create your models here.
