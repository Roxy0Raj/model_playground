from django.db import models

# Create your models here.

#every table in database is represented as a class
#every row in database is represented by an object of this class

class Student(models.Model):
    name = models.CharField(max_length = 100)
    roll_number = models.IntegerField()
