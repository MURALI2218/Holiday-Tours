from django.db import models
from django.utils import timezone 

# Create your models here.

class  Countries(models.Model):
    Country =  models.CharField(max_length=30, blank=   False, null=False)

class Weathers(models.Model):
    Weather = models.CharField(max_length=30, blank=False, null=False)
    
class Destinations(models.Model):
    country = models.ForeignKey(Countries, on_delete=models.CASCADE)
    weather = models.ForeignKey(Weathers, on_delete=models.CASCADE)
    state = models.CharField(max_length=30, blank=False, null= False)
    city = models.CharField(max_length=30,blank=False, null=False)
    cost = models.IntegerField(null=False, blank=False)
    days = models.IntegerField(null=False, blank=False)
    placeimage = models.ImageField(null=True,upload_to='desinationimages/' )

    def __str__(self):
        return self.city
    

class APPUsers(models.Model):
    ROLE_CHOICES = (('Admin', 'admin'), ('User', 'user'))
    name = models.CharField(max_length=50, null=False)
    email_id = models.EmailField(null=False)
    mobilenumber = models.BigIntegerField(null=False)
    password = models.CharField(null=False, max_length=128)
    date = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    role = models.CharField(max_length=10,choices=ROLE_CHOICES, default='User')
    profile_pic = models.ImageField(null=True, upload_to='usersprofile')

    def __str__(self):
        return self.name


class Bookings(models.Model):
    userdetail = models.ForeignKey(APPUsers,on_delete=models.CASCADE)
    destination = models.ForeignKey(Destinations,on_delete=models.CASCADE)
    planned_date = models.DateField(null =False)
    noofpeople = models.IntegerField(null=True)

    def __str__(self):
        return f"{self.userdetail.name} - {self.destination.city} "