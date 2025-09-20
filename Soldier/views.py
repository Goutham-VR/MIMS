from django.shortcuts import render,redirect
from Commander.models import *
from Soldier.models import*

# Create your views here.
def Profile(request):
    data=tbl_soldier.objects.get(id=request.session['sid'])
    return render(request,'Soldier/MyProfile.html',{'data':data})

def Editprofile(request):
    data=tbl_soldier.objects.get(id=request.session['sid'])
    desdata=tbl_designation.objects.all()
    if request.method=='POST':
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_mail')
        designation=tbl_designation.objects.get(id=request.POST.get('sel_des'))
        data.soldier_name=name
        data.soldier_mail=email
        data.designation=designation
        data.save()
        return render(request,'Soldier/Editprofile.html',{'msg':"Profile Updated"})
    else:
        return render(request,'Soldier/EditProfile.html',{'data':data,'des':desdata})

def ChangePassword(request):
    data=tbl_soldier.objects.get(id=request.session['sid'])
    dbpass=data.soldier_password
    if request.method=='POST':
        oldpassword=request.POST.get('txt_old')
        newpassword=request.POST.get('txt_new')
        retypepassword=request.POST.get('txt_retype')
        if dbpass==oldpassword:
            if newpassword==retypepassword:
                data.soldier_password=newpassword
                data.save()
                return render(request,'Soldier/ChangePassword.html',{'msg':"Password Updated"})
            else:
                return render(request,'Soldier/ChangePassword.html',{'msg1':"Password Does Not Match"})
        else:
            return render(request,'Soldier/ChangePassword.html',{'msg1':"Incorrect Current Password"})
    else:
        return render(request,'Soldier/ChangePassword.html')
    
def HomePage(request):
    return render(request,'Soldier/HomePage.html')

def Complaint(request):
    cmpdata=tbl_complaint.objects.filter(soldier=request.session['sid'])
    soldierid=tbl_soldier.objects.get(id=request.session['sid'])
    if request.method=='POST':
        title=request.POST.get('txt_title')
        content=request.POST.get('txt_content')
        tbl_complaint.objects.create(complaint_title=title,complaint_content=content,soldier=soldierid)
        return render(request,'Soldier/Complaint.html',{'msg':"Complaint Registered"})
    else:
        return render(request,'Soldier/Complaint.html',{'cmp':cmpdata})
    
def delcmt(request,dip):
    tbl_complaint.objects.get(id=dip).delete()
    return redirect('Soldier:Complaint')

def feedback(request):
    fdbdata=tbl_feedback.objects.filter(soldier=request.session['sid'])
    soldierid=tbl_soldier.objects.get(id=request.session['sid'])
    if request.method=='POSt':
        feedback=request.POST.get('txt_feedback')
        tbl_feedback.objects.create(feedback=feedback,soldier=soldierid)
        return render(request,'Soldier/Feedback.html',{'msg':"Feedback Updated"})
    else:
        return render(request,'soldier/Feedback.html',{'fdb':fdbdata})
    

def Mail(request):
    mldata=tbl_Mail.objects.all()
    if request.method=='POST':
        mail_to=request.POST.get('txt_mail')
        mail_subject=request.POST.get('txt_subject')
        mail_content=request.POST.get('txt_content')
        mail_file=request.POST.get('txt_file')
        tbl_Mail.objects.create(mail_subject=mail_subject,
                                mail_content=mail_content,
                                mail_file=mail_file)
        return render(request,'Commander/Mail.html',{'msg':"Mail Registered"})
    else:
        return render(request,'Commander/Mail.html',{'ml':mldata})
    

