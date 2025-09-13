
from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

class Task(models.Model):
    task_name=models.CharField(max_length=100)
    task_description=models.TextField()