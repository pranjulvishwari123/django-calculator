from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.shortcuts import render

def index(request):
    output = ""
    try:
        num1=int(request.POST.get('num1'))
        num2=int(request.POST.get('num2'))
        operation = request.POST.get('operation')
        
        
        if(operation=="add"):
            output=num1+num2
        elif(operation=="sub"):
            output=num1-num2
        elif(operation=="mul"):
            output=num1*num2
        elif(operation=="div"):
            output=num1/num2
    except:
        pass
    return render(request,"index.html",{"output": output})