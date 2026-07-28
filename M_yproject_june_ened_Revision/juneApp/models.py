from django.db import models

# Create your models here.

class StudentModel(models.Model):
    fname=models.CharField(max_length=200)
    lname=models.CharField(max_length=100)
    phone=models.IntegerField(max_length=10)

    def __str__(self):
        return self.fname
