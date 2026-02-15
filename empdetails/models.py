from django.db import models
# Create your models here.

class Employee(models.Model):
    empid = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    desg = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    office_address = models.CharField(max_length=255)
    sal = models.DecimalField(max_digits=10,decimal_places=2,default=1000)
    doj = models.DateField()