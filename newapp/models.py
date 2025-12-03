from django.db import models
class des(models.Model):
    name=models.CharField(max_length=10)
    age=models.CharField(max_length=3)
    password=models.CharField(max_length=10)

# Create your models here.
