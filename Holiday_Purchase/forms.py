from django  import forms

from .models import Countries, Weathers, Destinations,APPUsers, Bookings
from django.contrib.auth.hashers import make_password,check_password

from datetime import date
class Countriesform(forms.ModelForm):

    class Meta:
        model = Countries
        fields = ['Country']

class Weathersform(forms.ModelForm):
        
    class Meta:
        model = Weathers
        fields = '__all__'
        

class Destinationform(forms.ModelForm):
     
    class Meta:
        model = Destinations
        fields = '__all__'

    def save(self, commit=True):
        instance = super().save(commit=False)

        if not instance.placeimage:
            instance.placeimage = "No_image_available.svg.webp"  

        if commit:
            instance.save()

        return instance

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.forms.widgets import PasswordInput, EmailInput

class AppusersForm(forms.ModelForm):
   
    class Meta:
        model = APPUsers
        exclude = ['role', 'profile_pic']


    def clean(self):
        cleaned_data = super().clean()

        email = cleaned_data.get('email_id')
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confrimpassword")

        if APPUsers.objects.filter(email_id = email):
            raise forms.ValidationError("EmailID already Exists!!!")
        
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords does not match.")

        return cleaned_data
    
    def save(self, commit=True):
        user = super().save(commit=False)

        user.password = make_password(self.cleaned_data["password"])
        user.profile_pic = "usersprofile/No_image_available.svg.webp"

        if commit:
            user.save()

        return user
    

class Loginform(forms.Form):
        email_id = forms.EmailField(max_length=100, required=True)
        password = forms.CharField(max_length=128, required=True)


        def clean(self):
            cleaned_data = super().clean()

            email = cleaned_data.get("email_id")
            password = cleaned_data.get("password")

            try:
                userdetails = APPUsers.objects.get(email_id=email)
            except APPUsers.DoesNotExist:
                raise forms.ValidationError("Email does not exist.")

            if not check_password(password, userdetails.password):
                raise forms.ValidationError("The password is not valid.")

            return cleaned_data



class BookingsForm(forms.ModelForm):

    class Meta:
        model = Bookings
        fields = '__all__'

    def clean(self):
        cleaned_data = super().clean()

        planned_date = cleaned_data.get('planned_date')

        if planned_date and planned_date  < date.today():
            raise forms.ValidationError("Please Select Future Dates")

        return cleaned_data
