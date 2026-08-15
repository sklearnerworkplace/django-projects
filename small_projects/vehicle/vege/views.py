from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required(login_url="/login/")
def receipe(request):
    page = "receipe page"
    # data = request.POST
    # print(data)
    if request.method == "POST":
        data =  request.POST
        receipe_name = data.get('receipe_name')
        receipe_description = data.get('receipe_description')
        receipe_image = request.FILES.get('receipe_image')
        print(receipe_name )
        print(receipe_description)
        print(receipe_image)
        Receipe.objects.create(receipe_name=receipe_name,receipe_description=receipe_description,receipe_image=receipe_image)
        return redirect('/receipe/')
    
    receipe_data = Receipe.objects.all()
    # search code
    if request.GET.get('search'):
        print(request.GET.get('search'))
        receipe_data = receipe_data.filter(receipe_name__icontains = request.GET.get('search'))    
    return render(request, "receipe.html", context={"page":page, "receipe_data":receipe_data})
@login_required(login_url="/login/")
def delete_receipe(request, id):
    queryset = Receipe.objects.get(id=id)
    queryset.delete()
    return redirect('/receipe/')
@login_required(login_url="/login/")
def update_receipe(request, id):
    page = "update page"
    queryset = Receipe.objects.get(id=id)
    if request.method == "POST":
        data =  request.POST
        receipe_name = data.get('receipe_name')
        receipe_description = data.get('receipe_description')
        receipe_image = request.FILES.get('receipe_image')
        queryset.receipe_name = receipe_name
        queryset.receipe_description = receipe_description
        if receipe_image:
            queryset.receipe_image = receipe_image
        queryset.save()
        return redirect('/receipe/')
    
    return render(request, "update-receipe.html", context={"page":page, "queryset":queryset})

def register_page(request):
    page_title = "Register"
    if request.method == "POST":
        data = request.POST
        first_name = data.get('first_name')
        last_name = data.get('last_name')
        username = data.get('username')
        password = data.get('password')

        user =  User.objects.filter(username = username)
        if user.exists():
            messages.info(request, "username already taken")
            return redirect("/register/")
        # print(first_name)
        # print(last_name)
        # print(username)
        # print(password)
        # print("hello")
        user = User.objects.create(
            first_name=first_name,
            last_name=last_name,
            username=username
        )
        user.set_password(password)
        user.save()
        messages.info(request, "Account created succesfully")
        return redirect("/register/")
    return render(request, "register.html", context={"page_title":page_title})

def login_page(request):
    page_title = "login"
    if request.method == "POST":
        data = request.POST
        username = data.get('username')
        password = data.get('password')

        if not User.objects.filter(username=username).exists():
            messages.error(request, 'Invalid username')
            return redirect('/login/')

        user =  authenticate(username=username, password=password)

        if user is None:
            messages.error(request, "Invalid Password")
            return redirect('/login/')
        else:
            login(request, user)
            return redirect('/receipe/')
        
    return render(request, "login.html", context={"page_title":page_title})
@login_required(login_url="/login/")
def logout_page(request):
    logout(request)
    return redirect('/login/')