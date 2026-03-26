from django.db import models

# Create your models here.

class employees(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    dob = models.DateField()
    email= models.EmailField()
    emp_id = models.IntegerField()
