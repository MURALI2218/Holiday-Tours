from django.shortcuts import render, redirect
from django.http import HttpResponse


# Create your views here.
def index(request):
    return render(request,'index.html')


def favorite(request):
    return render(request,'favorite.html')

def countries(request):
    return render(request, 'countries.html')

def login(request):
    return render(request,'login.html')

def mycart(request):
    return render(request,'mycart.html')

def profile(request):
    return render(request,'profile.html')


