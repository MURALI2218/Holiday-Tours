from rest_framework import serializers

from Holiday_Purchase.models import Bookings,APPUsers, Destinations,Weathers, Countries

class WeatherSerializers(serializers.ModelSerializer):

    class Meta:
        model = Weathers
        fields = '__all__'

class CountrySerializer(serializers.ModelSerializer):

    class Meta:
        model = Countries
        fields = '__all__'


class AppusersSerializer(serializers.ModelSerializer):

    class Meta:
        model = APPUsers
        fields = ['id', 'name', 'email_id', 'mobilenumber', 'role', 'profile_pic']

class DestinationsSerializer(serializers.ModelSerializer):
    country = CountrySerializer(read_only=True)
    weather = WeatherSerializers(read_only = True)
    
    class Meta:
        model =Destinations
        fields = '__all__'


class BookingsSerializers(serializers.ModelSerializer):
    userdetail = AppusersSerializer(read_only=True)
    destination = DestinationsSerializer(read_only=True)

    class Meta:
        model = Bookings
        fields = '__all__'

        