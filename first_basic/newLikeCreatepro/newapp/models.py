from django.db import models


class Tour(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=23)
    place = models.CharField(max_length=100)

    def __str(self):
        return f"{self.name} - {self.age} - {self.place}"


# Create your models here.
