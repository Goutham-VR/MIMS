from django.shortcuts import render

# Create your views here.
def Number(request):
    if request.method=='POST':
        number1=request.POST.get('txtnum1')
        number2=request.POST.get('txtnum2')
        if number1>number2:
            large=number1
            small=number2
        else:
            large=number2
            small=number1
        return render(request,'Basics/Number.html',{'result':large,'small':small})
    else:
        return render(request,'Basics/Number.html')
    
def Calculator(request):
    if request.method=='POST':
        number1=int(request.POST.get('txtnum1'))
        number2=int(request.POST.get('txtnum2'))
        operation=request.POST.get('operation')

        result=None
        if operation=='+':
            result=number1+number2
        elif operation=='-':
            result=number1-number2
        elif operation=='*':
            result=number1*number2
        elif operation=='/':
            if number2==0:
                result='cannot divided by 0'
            else :
                result=number1/number2
        return render(request,'Basics/Calculator.html',{'result':result})
    else:
        return render(request,'Basics/Calculator.html')
        