from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def biryani(request):
    return render(request,'biryani.html')

def details(request):
    return HttpResponse("<h1>Go to Biryani's page and Have some Biryani with Coke, life will be lala....</h1>")