from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.shortcuts import render,HttpResponseRedirect
from .models import Customer,Measurement,Order
from .forms import CustomerRegistration,MeasurementForm,OrderForm




def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  # Redirect to home page after login
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

from django.contrib.auth.decorators import login_required

@login_required
def home_view(request):
    return render(request, 'home.html')

@login_required
def Add_show(request):
    if request.method=='POST':
        fm=CustomerRegistration(request.POST)
        if fm.is_valid():
            fm.save()
    else:
        fm=CustomerRegistration()
        cust=Customer.objects.all()
        
    return render(request,'Add_customer.html',{'form':fm, 'cust':cust})
@login_required
def Add_Mea(request):
    if request.method=='POST':
        fm=MeasurementForm(request.POST)
        if fm.is_valid():
            fm.save()
    else:
        fm=MeasurementForm()
        cust2=Measurement.objects.all()
        
    return render(request,'Add_measurement.html',{'form':fm,'cust':cust2})
@login_required
def Add_Order(request):
    if request.method=='POST':
        fm=OrderForm(request.POST)
        if fm.is_valid():
            fm.save()
    else:
        fm=OrderForm()
        cust1=Order.objects.all()
        
    return render(request,'Add_Order.html',{'form':fm,'cust':cust1})
@login_required
def delete_data(request,id):
    if request.method=='POST':
        pi=Customer.objects.get(pk=id)
        pi.delete()
        return HttpResponseRedirect('/')