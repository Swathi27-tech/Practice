from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate , login , logout
from django.contrib.auth.decorators import login_required

# Create your views here.
def Register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        first_name = request.POST.get('first_name', '')  
        last_name = request.POST.get('last_name', '')    
        email = request.POST.get('email', '') 
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
        else:
            user = User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            email=email
        )
        messages.success(request,"User Registered Successfully..!")
        return redirect('login')
    return render(request,'register.html')

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request,username = username, password = password)
        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            messages.error(request,"Invalid Credentials")
    return render(request,'login.html')

def user_logout(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')  
def home(request):
    return render(request, 'home.html', {'user': request.user})
