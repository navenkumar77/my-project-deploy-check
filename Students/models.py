from django.db import models

# Create your models here.

class Person(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField(null=True)
    email=models.EmailField()
    weight=models.FloatField(default=0.0)
    is_student=models.BooleanField(default=True)
    date_of_birth=models.DateField()
    created_at=models.DateTimeField(auto_now_add=True)
    feedback=models.TextField()

    def __str__(self):
        return self.name



    
