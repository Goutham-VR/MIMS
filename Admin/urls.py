from django.urls import path
from Admin import views

app_name="Admin"

urlpatterns = [
    path('District/',views.District,name="District"),
    path('deldis/<int:did>/',views.deldis,name="deldis"),
    path('editdis/<int:eid>/',views.editdis,name="editdis"),

    path('Department/',views.Department,name="Department"),
    path('deldep/<int:dip>/',views.deldep,name="deldep"),
    path('editdep/<int:eip>/',views.editdep,name="editdep"),

    path('Place/',views.Place,name="Place"),
    path('delplc/<int:diplc>/',views.delplc,name="delplc"),
    path('editplc/<int:pid>/',views.editplc,name="editplc"),

    path('Event/',views.Event,name="Event"),
    path('delevent/<int:did>',views.delevent,name="delevent"),
    path('editevent/<int:eid>',views.editevent,name="editevent"),
    
    path('Admin/',views.Admin,name="Admin"),

    path('Designation/',views.Designation,name="Designation"),


    path('viewcomplaint/',views.viewcomplaint,name="viewcomplaint"),

    path('Admin/',views.Admin,name="Admin"),

    path('ViewCommander/',views.viewCommander,name="ViewCommander"),
    path('Acceptcommander/<int:aid>',views.Acceptcommander,name="Acceptcommander"),
    path('Rejectcommander/<int:rid>',views.Rejectcommander,name="Rejectcommander"),
    
   path('ViewSoldier/',views.viewSoldier,name="ViewSoldier"), 
   path('AjaxSoldier/',views.AjaxSoldier,name="AjaxSoldier"), 

    path('chatpage/<int:id>',views.chatpage,name="chatpage"),
    path('ajaxchat/',views.ajaxchat,name="ajaxchat"),
    path('ajaxchatview/',views.ajaxchatview,name="ajaxchatview"),
    path('clearchat/',views.clearchat,name="clearchat"),
]