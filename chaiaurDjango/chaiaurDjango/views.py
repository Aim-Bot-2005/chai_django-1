from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    #return HttpResponse("Welcome to Home page")
    return render(request, 'index.html')

def contact(request):
    #return HttpResponse("Welcome to contact page")
    return render(request, 'contact.html')

def about(request):
    #return HttpResponse("Welcome to about page")
    return render(request, 'about.html')
