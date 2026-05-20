from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Customer
from django.contrib.auth import authenticate,login

# Create your views here.
def index(request):
    return render(request, 'giftapp/index.html')


def about(request):
    return render(request, 'about.html')

def blog(request):
    return render(request, 'blog.html')

def contact(request):
    return render(request, 'contact.html')

def login(request):
    request.session.flush()
    if request.method == 'POST':
        unm1=request.POST.get('unm')
        pw1=request.POST.get('pw')
        try:
            data=Customer.objects.get(pw=pw1)
            request.session['name'] = unm1
            request.session['data'] = data.id
            return redirect('/')
        except Exception:
            return render(request,'login.html')
        else:
            return render(request,'login.html')
        
    return render(request, 'login.html')

def regis(request):
    if request.method=='POST':
        cname=request.POST.get('cnm')
        cadd=request.POST.get('cadd')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        unm=request.POST.get('unm')
        pw=request.POST.get('pw')
        Cust=Customer(cname=cname,cadd=cadd,email=email,phone=phone,unm=unm,pw=pw)
        Cust.save()
        return render(request, 'login.html')
    else:
       return render(request, 'regis.html')

