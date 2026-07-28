from django.contrib import admin
from .models import EmployeeModel,BlogModel,CommentsModel

# Register your models here.
admin.site.register(EmployeeModel)
admin.site.register(BlogModel)
admin.site.register(CommentsModel)