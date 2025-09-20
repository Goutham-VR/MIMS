from django.urls import path
from Soldier import views
app_name="Soldier"

urlpatterns = [
    path('HomePage/',views.HomePage,name="HomePage"),
    path('Profile/',views.Profile,name="Profile"),
    path('EditProfile/',views.Editprofile,name="EditProfile"),
    path('ChangePassword/',views.ChangePassword,name="ChangePassword"),
    path('Complaint/',views.Complaint,name="Complaint"),
    path('delcmt/<int:dip>/',views.delcmt,name="delcmt"),
    path('Mail/',views.Mail,name="Mail"),

   
]