from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import Countriesform,Weathersform, Destinationform
from .models import Countries, Weathers, Destinations



def bookings(request):
    return render(request, 'admin pages/bookings.html')

def createplaces(request):
    countries = Countries.objects.all()
    weathers = Weathers.objects.all()
    destinatoin = Destinations.objects.all()


    if request.method == 'POST':

        if "savecountry" in request.POST :
            form = Countriesform(request.POST)
            if form.is_valid():
                form.save()
                countries= Countries.objects.all()
                return render(request, 'admin pages/createplaces.html', {'countries' : countries, 'success': "Country Added Successfully !!!"})
            else:
                return render(request, 'admin pages/createplaces.html', {'countryform' : form})
        if "saveseason" in request.POST:
            form = Weathersform(request.POST)
            if form.is_valid():
                form.save()
                weathers= Weathers.objects.all()
                return render(request, 'admin pages/createplaces.html', {'seasons' : weathers, 'successforweather': "Weather Added Successfully !!!"})
            
            else:
                return render(request, 'admin pages/createplaces.html', {'weatherform' : form})

        if "savedestination" in request.POST:
            form = Destinationform(request.POST)
            if form.is_valid():
                form.save()
                destinatoin = Destinations.objects.all()
                return render(request, 'admin pages/createplaces.html',{'destinations':destinatoin , 'destinationcreated': 'Destination Has Successfully Created'})
            
            else:
                return render(request, 'admin pages/createplaces.html', {'destinationform' : form})


    return render(request, 'admin pages/createplaces.html', {'countries' : countries, 'seasons':weathers,'destnation':destinatoin })



def users(request):
    return render(request, 'admin pages/users.html')   