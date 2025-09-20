from django.db import models

# Create your models here.
class tbl_district(models.Model):
    district_name=models.CharField(max_length=30)

class tbl_department(models.Model):
    department_name=models.CharField(max_length=30)

class tbl_place(models.Model):
    place_name=models.CharField(max_length=30)
    district=models.ForeignKey(tbl_district,on_delete=models.CASCADE)

class tbl_event(models.Model):
    event_name=models.CharField(max_length=30)
    event_date=models.DateField()

class tbl_designation(models.Model):
    designation_name=models.CharField(max_length=30)

class tbl_admin(models.Model):
    admin_name=models.CharField(max_length=30)
    admin_email=models.CharField(max_length=30)
    admin_password=models.CharField(max_length=30)
    admin_key = models.CharField(max_length=44, blank=True, null=True)
    