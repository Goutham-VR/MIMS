from django.shortcuts import render,redirect
from Guest.models import *
from Admin.models import *
from Commander.models import *

# Create your views here.

#photo=request.FILES.get(')

def Commander(request):
    cmddata=tbl_designation.objects.all()
    if request.method=='POST':
        name=request.POST.get('txtname')
        email=request.POST.get('txtmail')
        photo=request.FILES.get('file_photo')
        proof=request.FILES.get('file_proof')
        password=request.POST.get('txtpwd')
        designation=tbl_designation.objects.get(id=request.POST.get('txt_designation'))

        Commander=tbl_commander.objects.filter(commander_email=email).count()
        soldier=tbl_commander.objects.filter(commander_email=email).count()
        admin=tbl_commander.objects.filter(commander_email=email).count()

        if Commander>0 or soldier > 0 or admin >0:
            return render(request,"Guest/Commader.html",{'msg':"Email Already Exist"})
        else:
            tbl_commander.objects.create(commander_name=name,
            commander_email=email,
            commander_photo=photo,
            commander_proof=proof,
            commander_password=password,
            designation=designation)
            return render(request,'Guest/Commander.html',{'msg':"Registration Complete"})
    else:
        return render(request,'Guest/Commander.html',{'cmd':cmddata})

def Login(request):
    if request.method=='POST':
        email=request.POST.get('txt_mail')
        password=request.POST.get('txt_pwd')

        commcount=tbl_commander.objects.filter(commander_email=email,commander_password=password).count()
        soldiercount=tbl_soldier.objects.filter(soldier_mail=email,soldier_password=password).count()
        admincount=tbl_admin.objects.filter(admin_email=email,admin_password=password).count()

        if commcount>0:
            commdata=tbl_commander.objects.get(commander_email=email,commander_password=password)
            request.session['cid']=commdata.id
            return redirect('Commander:HomePage')
        elif soldiercount>0:
            soldata=tbl_soldier.objects.get(soldier_mail=email,soldier_password=password)
            request.session['sid']=soldata.id
            return redirect('Soldier:HomePage')
        
        else:
            return render(request,'Guest/Login.html',{'msg':"Invalid Login"})
    else:
        return render(request,'Guest/Login.html')
    
def index(request):
    return render(request,'Guest/index.html')
