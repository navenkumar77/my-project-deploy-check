from django.contrib import admin
from .models import Members


class MemberAdmin(admin.ModelAdmin):
    list_display = ("firstName", "lastname", "age", "phone", "date_of_joining")
    search_fields = ("firstName", "lastname")
    list_filter = ("age", "date_of_joining")


admin.site.register(Members, MemberAdmin)
# Register your models here.
