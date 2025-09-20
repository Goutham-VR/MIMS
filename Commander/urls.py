from django.urls import path
from Commander import views
app_name="Commander"

urlpatterns = [
    path('HomePage/',views.HomePage,name="HomePage"),
    path('Profile/',views.Profile,name="Profile"),
    path('EditProfile/',views.Editprofile,name="EditProfile"),
    path('ChangePassword/',views.ChangePassword,name="ChangePassword"),
    path('Soldier/',views.Soldier,name="Soldier"),
    path('delsol/<int:did>/',views.delsol,name="delsol"),
    path('editsol/<int:eid>/',views.editsol,name="editsol"),
    path('Complaint/',views.Complaint,name="Complaint"),
    path('delcmp/<int:dim>/',views.delcmp,name="delcmp"),
    path('feedback/',views.feedback,name="feedback"),
    # path('Mail/',views.Mail,name="Mail"),
    path('ViewEvents/',views.ViewEvents,name="ViewEvents"),

    path('Admin/',views.Admin,name="Admin"),
    path('chatpage/<int:id>',views.chatpage,name="chatpage"),
    path('ajaxchat/',views.ajaxchat,name="ajaxchat"),
    path('ajaxchatview/',views.ajaxchatview,name="ajaxchatview"),
    path('clearchat/',views.clearchat,name="clearchat"),


    # path('MailHome/',views.MailHome,name="MailHome"),
    path('starred/',views.starred,name='starred'),
    path('send/',views.send,name='send'),
    path('deletemail/<int:id>',views.deletemail,name='deletemail'),
    path('deletedmail/',views.deletedmail,name='deletedmail'),
    path('deletetrashmail/<int:id>',views.deletetrashmail,name='deletetrashmail'),
    path('viewmail/<int:id>',views.viewmail,name='viewmail'),
    path('ajaxmessage/',views.ajaxmessage,name='ajaxmessage'),
    path('ajaxaddfav/',views.ajaxaddfav,name='ajaxaddfav'),
]