from django.shortcuts import render,redirect
from Admin.models import *
from Commander.models import*
from datetime import datetime
from django.db.models import Q
import random
from cryptography.fernet import Fernet
from django.http import JsonResponse

# Create your views here.
def District(request):
    disdata=tbl_district.objects.all()
    if request.method=='POST':
        districtname=request.POST.get('txt_district')
        
        #insert qry
        tbl_district.objects.create(district_name=districtname)

        return render(request,'Admin/District.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/District.html',{'dis':disdata})

def deldis(request,did):
    tbl_district.objects.get(id=did).delete()
    return redirect('Admin:District')

def editdis(request,eid):
    disdata=tbl_district.objects.all()#for select

    editdata=tbl_district.objects.get(id=eid)#for edit data
    if request.method=='POST':
        districtname=request.POST.get('txt_district')
        editdata.district_name=districtname
        editdata.save()
        return render(request,'Admin/District.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/District.html',{'data':editdata,'dis':disdata})


def Department(request):
    depdata=tbl_department.objects.all()
    if request.method=='POST':
        departmentname=request.POST.get('txt_department')

        #insert qry
        tbl_department.objects.create(department_name=departmentname)

        return render(request,'Admin/Department.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/Department.html',{'dep':depdata})
    
def deldep(request,dip):
    tbl_department.objects.get(id=dip).delete()
    return redirect('Admin:Department')
    
def editdep(request,eip):
    depdata=tbl_department.objects.all()
    editdata=tbl_department.objects.get(id=eip)
    if request.method=='POST':
        departmentname=request.POST.get('txt_department')
        editdata.department_name=departmentname
        editdata.save()
        return render(request,'Admin/Department.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/Department.html',{'data':editdata,'dep':depdata})
    
def Place(request):
    disdata=tbl_district.objects.all()# for dropdown
    placedata=tbl_place.objects.all()#select
    if request.method=='POST':
        placename=request.POST.get('txt_place')
        district=tbl_district.objects.get(id=request.POST.get('sel_dis'))
        tbl_place.objects.create(place_name=placename,district=district)
        return render(request,'Admin/Place.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/Place.html',{'dis':disdata,'plc':placedata})
    
def delplc(request,diplc):
    tbl_place.objects.get(id=diplc).delete()
    return redirect('Admin:Place')

def editplc(request,pid):
    disdata=tbl_district.objects.all()# for dropdown
    placedata=tbl_place.objects.all()
    editdata=tbl_place.objects.get(id=pid)
    if request.method=='POST':
        placename=request.POST.get('txt_place')
        district=tbl_district.objects.get(id=request.POST.get('sel_dis'))
        editdata.place_name=placename
        editdata.district=district
        editdata.save()
        return render(request,'Admin/Place.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/Place.html',{'data':editdata,'plc':placedata,'dis':disdata})
    

def Event(request):
    eventdata=tbl_event.objects.all()  
    if request.method=='POST':
        eventname=request.POST.get('txt_event') 
        eventdate=request.POST.get('event_date') 

        tbl_event.objects.create(event_name=eventname,
                                 event_date=eventdate)
        


        return render(request,'Admin/Event.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/Event.html',{'event':eventdata})    
    
def delevent(request,did):
    tbl_event.objects.get(id=did).delete()
    return redirect('Admin:Event')

def editevent(request,eid):
    eventdata=tbl_event.objects.all()
    editdata=tbl_event.objects.get(id=eid) 
    if request.method=='POST':
        event=request.POST.get('txt_event')
        editdata.event_name=event
        editdata.save()
        return render(request,'Admin/Event.html',{'msg':"update"})
    else:
        return render(request,'Admin/Event.html',{'data':eventdata,'editdata':editdata})   
       
    
def Designation(request):
    desdata=tbl_designation.objects.all()
    if request.method=='POST':
        designationname=request.POST.get('txt_designation')
    

        tbl_designation.objects.create(designation_name=designationname)

        return render(request,'Admin/Designation.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/Designation.html',{'des':desdata})
    

def viewcomplaint(request):
    cmd=tbl_commander.objects.all()
    comp=tbl_complaint.objects.filter(commander__in=cmd)
    sld=tbl_soldier.objects.all()
    sold=tbl_complaint.objects.filter(soldier__in=sld)
    return render(request,"Admin/ViewComplaint.html",{'cmp':comp,'sold':sold})


def Reply(request,cmid):
    repdata=tbl_complaint.objects.get(id=cmid)
    if request.method=='POST':
        reply=request.POST.get('txt_reply')
        repdata.complaint_reply=reply
        repdata.save()
        return render(request,'Admin/ViewComplaint.html',{'msg':"Updated"})
    else:
        return render(request,'Admin/Reply.html',{'rep':repdata})
    

def feedback(request):
    cmd=tbl_commander.objects.all()
    comp=tbl_complaint.objects.filter(commander__in=cmd)
    sld=tbl_soldier.objects.all()
    sold=tbl_complaint.objects.filter(soldier__in=sld)
    return render(request,"Admin/ViewFeedback.html",{'cmp':comp,'sold':sold})

def delfdb(request,did):
    tbl_feedback.objects.get(id=did).delete()
    return redirect('Admin:Feedback')

def Admin(request):
    addata=tbl_designation.objects.all()
    addata=tbl_admin.objects.all()
    if request.method=='POST':
        name=request.POST.get('txtname')
        email=request.POST.get('txt_mail')
        password=request.POST.get('txtpwd') 
        
        tbl_admin.objects.create(admin_name=name,admin_email=email,admin_password=password)
        # addata.save()
        return render(request,'Admin/Admin.html',{'msg':"Registration Complete"})
    else:
        return render(request,'Admin/Admin.html',{'ad':addata})
    
    
def viewCommander(request):    
    vcmd=tbl_commander.objects.filter(commander_status=0)#new reg
    adata=tbl_commander.objects.filter(commander_status=1)#verified
    rdata=tbl_commander.objects.filter(commander_status=2)#reject
    return render(request,'Admin/ViewCommander.html',{'data':vcmd,'adata':adata,'rdata':rdata})

def Acceptcommander(request,aid):
    data=tbl_commander.objects.get(id=aid)
    data.commander_status=1
    data.save()
    return render(request,'Admin/ViewCommander.html',{'msg':"Verified"})

def Rejectcommander(request,rid):
    data=tbl_commander.objects.get(id=rid)
    data.commander_status=2
    data.save()
    return render(request,'Admin/ViewCommander.html',{'msg':"Rejected"})

def viewSoldier(request):
    cmdata=tbl_commander.objects.all()
    vsol=tbl_soldier.objects.all()
    return render(request,'Admin/ViewSoldier.html',{'data':vsol,'cmd':cmdata})

def AjaxSoldier(request):
    commander=tbl_soldier.objects.filter(commander=request.GET.get('deptid'))
    return render(request,'Admin/AjaxSoldier.html',{'data':commander})

#chat section-----------------------------------------------------------------------------------------------------------------------

def chatpage(request,id):
    admin  = tbl_admin.objects.get(id=id)
    connection = tbl_keys.objects.filter(admin=admin,commander=request.session["cid"]).count()
    if connection == 0:
        key = Fernet.generate_key()
        tbl_keys.objects.create(key_name=key.decode(),admin=tbl_admin.objects.get(id=admin.id),commander=tbl_commander.objects.get(id=request.session["cid"]))
        return render(request,"Admin/Chat.html",{"user":admin})
    else:
        return render(request,"Admin/Chat.html",{"user":admin})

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
    return render(request,"Admin/Chat.html")

def ajaxchatview(request):
    tid = request.GET.get("tid")
    commander = tbl_commander.objects.get(id=request.session["cid"])
    key = tbl_keys.objects.get(admin=tid,commander=commander)
    fernet = Fernet(key.key_name.encode())
    chat_data = tbl_chat.objects.filter((Q(chatcommander_from=commander) | Q(commander_to=commander)) & (Q(admin_from=tid) | Q(chatadmin_to=tid))).order_by('chat_time')
    for i in chat_data:
        # print(i.chat_content)   
        decryptedtext = fernet.decrypt(i.chat_content).decode()
        # print(decryptedtext)
        i.chat_content = decryptedtext
    return render(request,"Admin/ChatView.html",{"data":chat_data,"tid":int(tid)})

def clearchat(request):
    tbl_chat.objects.filter(Q(chatcommander_from=request.session["cid"]) & Q(chatadmin_to=request.GET.get("tid")) | (Q(admin_from=request.GET.get("tid")) & Q(commander_to=request.session["cid"]))).delete()
    return JsonResponse({"msg":"Chat Deleted Sucessfully...."})
