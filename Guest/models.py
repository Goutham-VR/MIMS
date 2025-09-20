from django.db import models
from Admin.models import *

# Create your models here.
class tbl_commander(models.Model):
    commander_name=models.CharField(max_length=30)
    commander_email=models.CharField(max_length=30)
    commander_photo=models.FileField(upload_to="Assets/Files/Commander/")
    commander_proof=models.FileField(upload_to="Assets/Files/Commander/")
    commander_password=models.CharField(max_length=30)
    commander_status=models.IntegerField(default=0)
    commander_key = models.CharField(max_length=44, blank=True, null=True)
    designation=models.ForeignKey(tbl_designation,on_delete=models.CASCADE)
