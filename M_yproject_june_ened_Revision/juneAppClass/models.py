from django.db import models

# Create your models here.

class EmployeeModel(models.Model):
    empName=models.CharField(max_length=50)
    empid=models.IntegerField(max_length=12)
    dept=models.CharField(max_length=12)

    def __str__(self):
        return self.empName
    
class BlogNestSer(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField()

    def __str__(self):
        return self.title

class CommentNestSer(models.Model):
    blog=models.ForeignKey(BlogNestSer,on_delete=models.CASCADE,related_name='comments')
    comment=models.TextField()

    def __str__(self):
        return self.comment