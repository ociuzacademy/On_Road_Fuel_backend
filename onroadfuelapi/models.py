from django.db import models

# Create your models here.
class tb_user_register(models.Model):
    usr_id = models.CharField(max_length=100, blank=True)
    name = models.CharField(max_length=100, default="")
    email = models.EmailField(max_length=100, default="")
    phn = models.CharField(max_length=100, default="")
    uname = models.CharField(max_length=100, default="")
    pswd = models.CharField(max_length=100, default="")
    usr_loc = models.CharField(max_length=100, default="")


class tb_fuel_register(models.Model):
    fuel_id=models.CharField(max_length=100,default="")
    name=models.CharField(max_length=100,default="")
    email=models.EmailField(max_length=100,default="")
    phn=models.CharField(max_length=100,default="")
    uname=models.CharField(max_length=100,default="")
    pswd=models.CharField(max_length=100,default="")
    fuel_loc=models.CharField(max_length=100,default="")


 
class tb_buy_prdct(models.Model): 
    ltr=models.CharField(max_length=100,default="") 
    type=models.CharField(max_length=100,default="") 
    date=models.CharField(max_length=100,default="")
    time=models.CharField(max_length=100,default="")
    fuels_id=models.ForeignKey(tb_fuel_register,on_delete=models.CASCADE,blank=True,null=True)
    users_id=models.ForeignKey(tb_user_register,on_delete=models.CASCADE,blank=True,null=True)
    price=models.CharField(max_length=100,default="") 
    dlvry_status=models.CharField(max_length=100,default="")



# class tb_booking(models.Model):
#     dlvry_status=models.CharField(max_length=100,default="") 
#     fuels_id=models.ForeignKey(tb_fuel_register,on_delete=models.CASCADE,blank=True,null=True)
#     users_id=models.ForeignKey(tb_user_register,on_delete=models.CASCADE,blank=True,null=True)