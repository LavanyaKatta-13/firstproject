from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def chocolates(request):
    return render(request,'chocolates.html')

def details(request):
    return HttpResponse('<h1>Buy Some Chocolates🍫......</h1>')