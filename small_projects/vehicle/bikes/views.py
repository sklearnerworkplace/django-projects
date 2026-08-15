from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    # return HttpResponse("hello world!")
    # or
    peoples = [
        {'name': 'rama', 'age':26},
        {'name': 'shiva', 'age':32},
        {'name': 'raj', 'age':16},
        {'name': 'mahi', 'age':17},
        {'name': 'rahul', 'age':29},
        ]
    return render(request, "index.html", context={'peoples':peoples})

def service(request):
    page_name = "Service Page"
    return render(request, "service.html", context={'page_name':page_name})
def about(request):
    page_name = "About Page"
    return render(request, "about.html", context={'page_name':page_name})
def contact_us(request):
    page_name = "Contact Us Page"
    return render(request, "contact_us.html", context={'page_name':page_name})