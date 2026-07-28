from django.db import models

# Create your models here.

class EmployeeModel(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    branch=models.CharField(max_length=100)

    # class Meta:
    #     # ordering = ['id']

class BlogModel(models.Model):
    blog_title=models.CharField(max_length=100)
    blog_body=models.CharField(max_length=100)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.blog_title



class CommentsModel(models.Model):
    comment=models.CharField(max_length=100)
    blog=models.ForeignKey(BlogModel,on_delete=models.CASCADE, related_name='comments')

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.comment