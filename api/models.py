from django.db import models

# Create your models here.

class UserMaster(models.Model):
    id=models.AutoField(primary_key=True)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=255)
    is_admin=models.BooleanField(default=False)


class EmployeeMaster(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    photo=models.ImageField(upload_to="emp_pic/",null=True,blank=True)
    is_deleted=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    created_by=models.ForeignKey(UserMaster,on_delete=models.SET_NULL,null=True,blank=True)