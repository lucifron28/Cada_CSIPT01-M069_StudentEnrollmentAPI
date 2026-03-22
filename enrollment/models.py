from django.db import models

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100,unique=True)
    age = models.PositiveIntegerField()
    student_number = models.CharField(max_length=20, unique=True)
    course = models.CharField(max_length=100)
    year_level = models.PositiveIntegerField()
