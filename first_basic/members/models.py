from django.db import models


class Members(models.Model):
    firstName = models.CharField(max_length=1000)
    lastname = models.CharField(max_length=200)
    age = models.IntegerField(default=23)
    phone = models.IntegerField(default=1234567890)
    date_of_joining = models.DateField(null=True)

    def __str__(self):
        return self.firstName


# Create your models here.
