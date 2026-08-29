from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Destinations, Weathers, Countries,APPUsers, Bookings
from .forms import AppusersForm, Loginform, BookingsForm


from django.contrib.auth.models import auth

from django.contrib.auth import authenticate, login, logout
# Create your views here.

def index(request):
    user_id = request.session.get('user_id')
    if user_id:
        userdetail = APPUsers.objects.get(id=user_id)

    else:
        userdetail = None

    countries = Countries.objects.all()
    weathers = Weathers.objects.all()
    destinatoin = Destinations.objects.all()

    return render(request,'index.html',{'countries' : countries, 'seasons' : weathers, 'destinations':destinatoin, 'userdetail':userdetail })


def favorite(request):
    return render(request,'favorite.html')

def countries(request):
    countries = Countries.objects.all() 
    return render(request, 'countries.html', {'countries' : countries})

def topratedplaces(request):
    return render(request, 'topratedplaces.html')

def login(request):
    if request.method == 'POST':
        if 'loginuser' in request.POST:
            formlg = Loginform(request.POST)
            if formlg.is_valid():
                
                useremail = formlg.cleaned_data['email_id']
                userdetail = APPUsers.objects.get(email_id=useremail)
                
                request.session['user_id'] = userdetail.id
                request.session['user_role'] = userdetail.role
                print(dict(request.session) )

                return redirect('Holiday_Purchase:home')
            
            else: return render(request,'login.html', {"formlg" : formlg})
            
    return render(request,'login.html')

def signup(request):

    if request.method == "POST":
        form = AppusersForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect('Holiday_Purchase:login')

        return render(request, "signup.html", {"formup": form})

    return render(request, "signup.html") 

def logout(request):
    request.session.flush()
    return redirect('Holiday_Purchase:home')       

def mycart(request):
    return render(request,'mycart.html')

from django.contrib import messages

def profile(request):
    user_id = request.session.get('user_id')

    if not user_id:
       
        return redirect('Holiday_Purchase:login')

    userdetail = APPUsers.objects.get(id=user_id)
    return render(request, 'profile.html', {
        'userdetail': userdetail
    })
    

def filterbyclimate(request, id, weather):
    filter_id = id
    places = Destinations.objects.filter(weather_id = filter_id)
    climate = Weathers.objects.get(id = filter_id ).Weather
    return render(request, 'filters.html',{'places':places, "climate":climate})


def resetpassword(request):
    return render(request, 'resetpassword.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import APPUsers

def profile(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('Holiday_Purchase:login')

    userdetail = APPUsers.objects.get(id=user_id)
    return render(request, 'profile.html', {
        'userdetail': userdetail
    })

def update_name(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('Holiday_Purchase:login')

    if request.method == 'POST':
        new_name = request.POST.get('new_name', '').strip()
        
        if new_name:
            userdetail = APPUsers.objects.get(id=user_id)
            userdetail.name = new_name
            userdetail.save()
            messages.success(request, "Name updated successfully!")
        else:
            messages.error(request, "Name cannot be empty.")

    return redirect('Holiday_Purchase:profile')

def update_email(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('Holiday_Purchase:login')

    if request.method == "POST":
        new_email = request.POST.get('new_email', '').strip()

        if new_email:
            userdetail = APPUsers.objects.get(id = user_id)
            userdetail.email_id = new_email
            userdetail.save()
            messages.success(request, "Email updated successfully!")
        else:
            messages.error(request, "Email cannot be empty.")
            
    return redirect('Holiday_Purchase:profile')

def upload_profile(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('Holiday_Purchase:login')
  
    if request.method == "POST":
       
        # if 'profile_pic' not in request.FILES:
            
        #     return redirect('Holiday_Purchase:profile')

        image = request.FILES['profile_pic']

        userdetail = APPUsers.objects.get(id=user_id)
        userdetail.profile_pic = image
        userdetail.save()

        messages.success(request, "Profile picture updated successfully.")

        return redirect('Holiday_Purchase:profile')

    return redirect('Holiday_Purchase:profile')


def bookdestination(request, id):
    
    user_id = request.session.get('user_id')

    if not user_id:
            return redirect('Holiday_Purchase:login')
    else:
        userdetail = None
    if user_id:
            userdetail = APPUsers.objects.get(id=user_id)
                
    destinationid =id
    desti = get_object_or_404(Destinations, id=id)
    if request.method == 'POST':
        if 'bookdestination' in request.POST:
            formub = BookingsForm(request.POST)
            if formub.is_valid():
                booking = formub.save(commit=False)

                booking.userdetails = userdetail
                booking.destination = desti

                booking.save()

                return redirect('Holiday_Purchase:home')

            else:
                desti = Destinations.objects.get(id = destinationid)
                return render(request,'booking.html', {'form':formub, 'desti':desti, 'userdetail':userdetail })
    

    if desti:
        return render(request,'booking.html', {'desti':desti, 'userdetail':userdetail })

    else:
       return redirect('Holiday_Purchase:home')