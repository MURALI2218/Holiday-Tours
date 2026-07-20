from django  import forms

from .models import Countries, Weathers, Destinations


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
          fields = "__all__"


