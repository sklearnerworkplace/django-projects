from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.clickjacking import xframe_options_sameorigin
# Create your views here.
@login_required(login_url="/login/")
def home(request):
    # language = Language(name="Python")
    # language.save()
    # concepts = Concepts(concept_name="introduction", language_id=language)
    # concepts.save()
    # topic = Topics(topic_name="python explain", language_id=language, concepts_id=concepts)
    # topic.save()
    page_title = "Admin Dashboard"
    return render(request, "dashboard.html", context={"page_title":page_title})

@login_required(login_url="/login/")
# @xframe_options_sameorigin
def overview(request):
    page_title = "dashboard"
    return render(request, "overview.html", context={"page_title":page_title})

@login_required(login_url="/login/")
def add(request):
    page_title = "add"
    # data = request.POST
    # print(data)
    if request.method == "POST":
        data = request.POST
        print(data)
        language_name = data.get('name')
        concepts = data.getlist('concept_name')
        language_name = data.get('name')
        concepts = data.getlist('concept_name')
        language = Language(name=language_name)
        language.save()
        print(language_name)
        concept_list = []
        for concept in concepts:
            concept_list.append(Concepts(concept_name=str(concept), language_id=language.id))
        Concepts.objects.bulk_create(concept_list)
        return redirect("/add/")
    return render(request, "add.html", context={"page_title":page_title})

@login_required(login_url="/login/")
def my_courses(request):
    page_title = "my courses"
    # courses = Language.objects.values()
    courses = Language.objects.all()
    print(courses)
    id_list = []
    for course in courses:
        id_list.append(course.id)
    print(id_list)
    print("hello ")
    concepts = Concepts.objects.filter(language_id__in = id_list).values()
    print(concepts)
    return render(request, "my_courses.html", context={"page_title":page_title,"courses":courses})

@login_required(login_url="/login/")
def course(request, id):
    page_title = "courses"
    language = Language.objects.get(id = id)
    concepts = Concepts.objects.filter(language_id = id).values()
    print(concepts)
    language_name = language.name
    page_title = language_name + " Course"
    return render(request, "course.html", context={"page_title":page_title, "language_name":language_name, "concepts":concepts})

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
            return redirect('/')
        
    if request.user.is_authenticated:
            return redirect('/')
    
    return render(request, "login.html", context={"page_title":page_title})

def logout_page(request):
    logout(request)
    return redirect('/login/')

# from myapp.models import Member
# member_list = [
#     Member(firstname="Alice", lastname="Smith"),
#     Member(firstname="Bob", lastname="Jones"),
# ]
# # Inserts all records in a single database query
# Member.objects.bulk_create(member_list)
