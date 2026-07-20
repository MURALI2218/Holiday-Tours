from django.db import models

# Create your models here.

class  Countries(models.Model):
    Country =  models.CharField(max_length=30, blank=   False, null=False)

class Weathers(models.Model):
    Weather = models.CharField(max_length=30, blank=False, null=False)

class Destinations(models.Model):
    country_id = models.ForeignKey(Countries, on_delete=models.CASCADE)
    Weather_id = models.ForeignKey(Weathers, on_delete=models.CASCADE)
    state = models.CharField(max_length=30, blank=False, null= False)
    city = models.CharField(max_length=30,blank=False, null=False)
    cost = models.IntegerField(null=False, blank=False)
    days = models.IntegerField(null=False, blank=False)

    def __str__(self):
        return self.city
