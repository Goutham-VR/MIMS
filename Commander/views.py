from django.shortcuts import render,redirect
from Guest.models import *
from Commander.models import *
from Admin.models import *
from datetime import datetime
from django.db.models import Q
import random
from cryptography.fernet import Fernet
from django.http import JsonResponse


# Create your views here.
def HomePage(request):
    return render(request,'Commander/HomePage.html')

def Adminlist(request):
    admin = tbl_admin.objects.all()
    return render(request,'Commander/Admin.html',{"data":admin})

def Profile(request):
    data=tbl_commander.objects.get(id=request.session['cid'])
    return render(request,'Commander/Myprofile.html',{'data':data})

def Editprofile(request):
    data=tbl_commander.objects.get(id=request.session['cid'])
    desdata=tbl_designation.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_mail')
        designation=tbl_designation.objects.get(id=request.POST.get('sel_des'))
        data.commander_name=name
        data.commander_email=email
        data.designation=designation
        data.save()
        return render(request,'Commander/Editprofile.html',{'msg':"Profile Updated"})
    else:
        return render(request,'Commander/EditProfile.html',{'data':data,'des':desdata})

def ChangePassword(request):
    data=tbl_commander.objects.get(id=request.session['cid'])
    dbpass=data.commander_password
    if request.method=='POST':
        oldpassword=request.POST.get('txt_old')
        newpassword=request.POST.get('txt_new')
        retypepassword=request.POST.get('txt_retype')
        if dbpass==oldpassword:
            if newpassword==retypepassword:
                data.commander_password=newpassword
                data.save()
                return render(request,'Commander/ChangePassword.html',{'msg':"Password Updated"})
            else:
                return render(request,'Commander/ChangePassword.html',{'msg1':"Password Does Not Match"})
        else:
            return render(request,'Commander/ChangePassword.html',{'msg1':"Incorrect Current Password"})
    else:
        return render(request,'Commander/ChangePassword.html')

def Soldier(request):
    des=tbl_designation.objects.all()
    slddata=tbl_soldier.objects.all()
    if request.method=='POST':
        name=request.POST.get('txtname')
        email=request.POST.get('txt_mail')
        password=request.POST.get('txt_pwd')
        commanderid=tbl_commander.objects.get(id=request.session['cid'])
        designation=tbl_designation.objects.get(id=request.POST.get('txt_designation'))

        tbl_soldier.objects.create(soldier_name=name,
                                    soldier_mail=email,
                                    soldier_password=password,
                                    designation=designation,
                                    commander=commanderid)
        return render(request,'Commander/Soldier.html',{'msg':"Registration Complete"})
    else:
        return render(request,'Commander/Soldier.html',{'sld':des,'sol':slddata})
    
def delsol(request,did):
    tbl_soldier.objects.get(id=did).delete()
    return redirect('Commander:Soldier')

def editsol(request,eid):
    slddata=tbl_soldier.objects.all()#select
    editdata=tbl_soldier.objects.get(id=eid)#editdata
    des=tbl_designation.objects.all()#dropdown

    if request.method=='POST':
        soldier_name=request.POST.get('txt_name')
        soldier_mail=request.POST.get('txt_mail')
        soldier_designation=request.POST.get('txt_designation')
        editdata.soldier_name=soldier_name
        editdata.soldier_mail=soldier_mail
        editdata.designation=soldier_designation
        editdata.save()
        return render(request,'Commander/soldier.html',{'msg':"update"})
    else:
        return render(request,'Commander/Soldier.html',{'sol':slddata,'editdata':editdata,'sld':des})   
    

def Complaint(request):
    cmpdata=tbl_complaint.objects.filter(commander=request.session['cid'])
    commanderid=tbl_commander.objects.get(id=request.session['cid'])
    if request.method=='POST':
        title=request.POST.get('txt_title')
        content=request.POST.get('txt_content')
        tbl_complaint.objects.create(complaint_title=title,complaint_content=content,commander=commanderid)
        return render(request,'Commander/Complaint.html',{'msg':"Complaint Registered"})
    else:
        return render(request,'Commander/Complaint.html',{'cmp':cmpdata})
    
def delcmp(request,dim):
    tbl_complaint.objects.get(id=dim).delete()
    return redirect('Commander:Complaint')
    
def feedback(request):
    fdbdata=tbl_feedback.objects.filter(commander=request.session['cid'])
    commanderid=tbl_commander.objects.get(id=request.session['cid'])
    if request.method=='POSt':
        feedback=request.POST.get('txt_feedback')
        tbl_feedback.objects.create(feedback=feedback,commander=commanderid)
        return render(request,'Commander/Feedback.html',{'msg':"Feedback Updated"})
    else:
        return render(request,'commander/Feedback.html',{'fdb':fdbdata})
    
# def Mail(request):
#     mldata=tbl_Mail.objects.all()
#     if request.method=='POST':
#         mail_to=request.POST.get('txt_mail')
#         mail_subject=request.POST.get('txt_subject')
#         mail_content=request.POST.get('txt_content')
#         mail_file=request.POST.get('txt_file')
#         tbl_Mail.objects.create(mail_subject=mail_subject,
#                                 mail_content=mail_content,
#                                 mail_file=mail_file)
#         return render(request,'Commander/Mail.html',{'msg':"Mail Registered"})
#     else:
#         return render(request,'Commander/Mail.html',{'ml':mldata})
    

def Soldier(request):
    desdata=tbl_designation.objects.all()
    data=tbl_soldier.objects.filter(commander=request.session['cid'])
    if request.method=='POST':
        name=request.POST.get('txtname')
        email=request.POST.get('txt_mail')
        password=request.POST.get('txt_pwd')
        designation=tbl_designation.objects.get(id=request.POST.get('txt_designation'))

        Commander=tbl_soldier.objects.filter(soldier_mail=email).count()
        soldier=tbl_commander.objects.filter(commander_email=email).count()
        admin=tbl_admin.objects.filter(admin_email=email).count()

        if soldier > 0 or Commander>0 or  admin >0:
            return render(request,'Commander/Soldier.html',{'msg':"Email Already Exist"})
        else:
            tbl_soldier.objects.create(soldier_name=name,
            soldier_mail=email,
            designation=designation,
            soldier_password=password,
            commander=tbl_commander.objects.get(id=request.session['cid']))
            return render(request,'Commander/Soldier.html',{'msg':"Registration Complete"})
    else:
        return render(request,'Commander/Soldier.html',{'sol': data,'des':desdata})

def ViewEvents(request):
    eventdata=tbl_event.objects.all()
    return render(request,'Commander/ViewEvents.html',{'event':eventdata})
    
#chat section-----------------------------------------------------------------------------------------------------------------
def Admin(request):
    data=tbl_admin.objects.all()
    return render(request,'Commander/Admin.html',{'data':data})

def chatpage(request,id):
    admin  = tbl_admin.objects.get(id=id)
    connection = tbl_keys.objects.filter(admin=admin,commander=request.session["cid"]).count()
    if connection == 0:
        key = Fernet.generate_key()
        tbl_keys.objects.create(key_name=key.decode(),admin=tbl_admin.objects.get(id=admin.id),commander=tbl_commander.objects.get(id=request.session["cid"]))
        return render(request,"Commander/Chat.html",{"user":admin})
    else:
        return render(request,"Commander/Chat.html",{"user":admin})

def ajaxchat(request):
    from_commander = tbl_commander.objects.get(id=request.session["cid"])
    to_admin = tbl_admin.objects.get(id=request.POST.get("tid"))
    key = tbl_keys.objects.get(admin=to_admin,commander=request.session["cid"])
    # print(key.key_name.encode())
    fernet = Fernet(key.key_name.encode())
    # print("fernet" , fernet)
    encryptedtext = fernet.encrypt(request.POST.get("msg").encode())
    # print("encryptedtext" , encryptedtext)
    tbl_chat.objects.create(chat_content=encryptedtext,chat_time=datetime.now(),chatcommander_from=from_commander,chatadmin_to=to_admin,chat_file=request.FILES.get("file"))
    return render(request,"Commander/Chat.html")

def ajaxchatview(request):
    tid = request.GET.get("tid")
    commander = tbl_commander.objects.get(id=request.session["cid"])
    key = tbl_keys.objects.get(admin=tid,commander=commander)
    fernet = Fernet(key.key_name.encode())
    chat_data = tbl_chat.objects.filter((Q(chatcommander_from=commander) | Q(chatcommander_to=commander)) & (Q(chatadmin_from=tid) | Q(chatadmin_to=tid))).order_by('chat_time')
    for i in chat_data:
        # print(i.chat_content)   
        decryptedtext = fernet.decrypt(i.chat_content).decode()
        # print(decryptedtext)
        i.chat_content = decryptedtext
    return render(request,"Commander/ChatView.html",{"data":chat_data,"tid":int(tid)})

def clearchat(request):
    tbl_chat.objects.filter(Q(chatcommander_from=request.session["cid"]) & Q(chatadmin_to=request.GET.get("tid")) | (Q(admin_from=request.GET.get("tid")) & Q(commander_to=request.session["cid"]))).delete()
    return JsonResponse({"msg":"Chat Deleted Sucessfully...."})















#mail
def ajaxmessage(request):
    # if 'uid' not in request.session:
    #     return redirect("Guest:index")
    user = tbl_user.objects.get(user_email=request.GET.get("to"))
    print(type(user.user_key))
    fernet = Fernet(user.user_key.encode())
    message = request.GET.get("message")
    if message is None:
        return JsonResponse({'msg': "Missing message"}, status=400)
    encryptedtext = fernet.encrypt(message.encode())
    tbl_mail.objects.create(
        user_from=tbl_user.objects.get(id=request.session["uid"]),
        user_to=tbl_user.objects.get(id=user.id),
        mail_subject=request.GET.get("subject"),
        mail_content=encryptedtext,
        mail_time=datetime.now()
    )
    return JsonResponse({'msg':"Mail Send Sucessfully.."})

def starred(request):
    # if 'uid' not in request.session:
    #     return redirect("Guest:index")
    mail = tbl_mail.objects.filter(tbl_wishlist__user=request.session["uid"],mail_status=0)
    return render(request,"User/Starred.html",{"mail":mail})

def ajaxaddfav(request):
    # if 'uid' not in request.session:
    #     return redirect("Guest:index")
    mailcount = tbl_wishlist.objects.filter(mail=request.GET.get("mailid"),user=request.session["uid"]).count()
    if mailcount > 0:
        tbl_wishlist.objects.get(mail=request.GET.get("mailid"),user=request.session["uid"]).delete()
        return JsonResponse({"msg":"Mail Remove From Favourite"})
    else:
        tbl_wishlist.objects.create(
            mail=tbl_mail.objects.get(id=request.GET.get("mailid")),
            user=tbl_user.objects.get(id=request.session["uid"])
        )
        return JsonResponse({"msg":"Mail Added To Favourite"})

def deletemail(request, id):
    # if 'uid' not in request.session:
    #     return redirect("Guest:index")
    msg = tbl_mail.objects.get(id=id)
    msg.mail_status = 1
    msg.save()
    return render(request,"User/Homepage.html", {"msg":"Mail Deleted"})

def send(request):
    # if 'uid' not in request.session:
    #     return redirect("Guest:index")
    mail = tbl_mail.objects.filter(user_from=request.session["cid"],mail_status__lte=1)
    return render(request,"User/Send.html",{"mail":mail})

def deletedmail(request):
    # if 'uid' not in request.session:
    #     return redirect("Guest:index")
    mail = tbl_mail.objects.filter(user_to=request.session["uid"],mail_status=1)
    return render(request,"User/DeletedMail.html",{"mail":mail})

def deletetrashmail(request, id):
    # if 'uid' not in request.session:
    #     return redirect("Guest:index")
    mail = tbl_mail.objects.get(id=id)
    mail.user_to = None
    mail.save()
    return render(request,"User/DeletedMail.html", {"msg":"Mail Deleted"})

def viewmail(request, id):
    # if 'uid' not in request.session:
    #     return redirect("Guest:index")
    if request.method == "POST":
        fernet = Fernet(request.POST.get("txt_key").encode())
        print(fernet)
        mail = tbl_mail.objects.get(id=id)
        print(mail.mail_content)
        cont = fernet.decrypt(mail.mail_content).decode()
        return render(request, "User/ViewMail.html",{"mail":mail,"cont":cont})
    return render(request, "User/ViewMail.html")

