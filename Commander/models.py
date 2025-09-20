from django.db import models
from Admin.models import *
from Guest.models import *

# Create your models here.
class tbl_soldier(models.Model):
    soldier_name= models.CharField(max_length=30)
    soldier_mail=models.CharField(max_length=30)
    soldier_password=models.CharField(max_length=30)
    soldier_key = models.CharField(max_length=44, blank=True, null=True)
    #soldier_photo=models.FileField(upload_to="Assets/Files/Soldier/")
    designation=models.ForeignKey(tbl_designation,on_delete=models.CASCADE)
    commander=models.ForeignKey(tbl_commander,on_delete=models.CASCADE)

class tbl_complaint(models.Model):
    complaint_title=models.CharField(max_length=50)
    complaint_content=models.CharField(max_length=500)
    complaint_date=models.DateField(auto_now_add=True)
    complaint_reply=models.CharField(max_length=30,default="Pending")
    complaint_status=models.IntegerField(default=0)
    commander=models.ForeignKey(tbl_commander,on_delete=models.CASCADE,null=True)
    soldier=models.ForeignKey(tbl_soldier,on_delete=models.CASCADE,null=True)

class tbl_feedback(models.Model):
    feedback=models.CharField(max_length=500)
    commander=models.ForeignKey(tbl_commander,on_delete=models.CASCADE,null=True)
    soldier=models.ForeignKey(tbl_soldier,on_delete=models.CASCADE,null=True)

class tbl_mail(models.Model):
    mail_subject=models.CharField(max_length=500)
    mail_file=models.FileField(upload_to="Assets/Files/Mail/")
    mail_date=models.DateField(auto_now_add=True)
    mail_time = models.TimeField(auto_now_add=True)
    # mail_content=models.CharField(max_length=500)
    mail_content = models.BinaryField(max_length=10000)
    mailfrom_admin=models.ForeignKey(tbl_admin,on_delete=models.CASCADE,related_name="mailfrom_admi",null=True)
    mailto_admin=models.ForeignKey(tbl_admin,on_delete=models.CASCADE,related_name="mailto_admin",null=True)
    mailfrom_commander=models.ForeignKey(tbl_commander,on_delete=models.CASCADE,related_name="mailfrom_commander",null=True)
    mailto_commander=models.ForeignKey(tbl_commander,on_delete=models.CASCADE,related_name="mailto_commander",null=True)
    mailfrom_soldier=models.ForeignKey(tbl_soldier,on_delete=models.CASCADE,related_name="mailfrom_soldier",null=True)
    mailto_soldier=models.ForeignKey(tbl_soldier,on_delete=models.CASCADE,related_name="mailto_soldier",null=True)


class tbl_mail(models.Model):
    mail_subject = models.CharField(max_length=30)
    mail_status = models.IntegerField(default=0)
    mail_date = models.DateField(auto_now_add=True)
    mail_time = models.TimeField(auto_now_add=True)
    mail_content = models.BinaryField(max_length=10000)
    user_from = models.ForeignKey(tbl_user, on_delete=models.CASCADE, related_name='mails_sent',null=True)
    user_to = models.ForeignKey(tbl_user, on_delete=models.CASCADE, related_name='mails_received',null=True)

class tbl_chat(models.Model):
    chat_content = models.BinaryField(max_length=10000)
    chat_time = models.DateTimeField()
    chat_file = models.FileField(upload_to='Assets/ChatFiles/')
    chatadmin_from = models.ForeignKey(tbl_admin,on_delete=models.CASCADE,related_name="chatadmin_from", null=True)
    chatadmin_to = models.ForeignKey(tbl_admin,on_delete=models.CASCADE,related_name="chatadmin_to", null=True)
    chatcommander_from = models.ForeignKey(tbl_commander,on_delete=models.CASCADE,related_name="chatcommander_from", null=True)
    chatcommander_to = models.ForeignKey(tbl_commander,on_delete=models.CASCADE,related_name="chatcommander_to", null=True)
    chatsoldier_from = models.ForeignKey(tbl_soldier,on_delete=models.CASCADE,related_name="chatsoldier_from", null=True)
    chatsoldier_to = models.ForeignKey(tbl_soldier,on_delete=models.CASCADE,related_name="chatsoldier_to", null=True)

class tbl_keys(models.Model):
    key_name = models.TextField()
    admin = models.ForeignKey(tbl_admin, on_delete=models.CASCADE)
    commander = models.ForeignKey(tbl_commander, on_delete=models.CASCADE)
