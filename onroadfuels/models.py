from django.db import models

# Create your models here.

class tb_add_prdct(models.Model):
    dieselprice=models.CharField(max_length=100,default="")
    petrolprice=models.CharField(max_length=100,default="")


class tb_admin_register(models.Model):
    email=models.EmailField(max_length=100,default="")
    uname=models.CharField(max_length=100,default="")
    pswd=models.CharField(max_length=100,default="")