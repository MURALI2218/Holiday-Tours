from django.contrib import admin
from Holiday_Purchase.models import Bookings

# Register your models here.

from django.contrib import admin
from Holiday_Purchase.models import Bookings

@admin.register(Bookings)
class BookingAdmin(admin.ModelAdmin):
    list_display = [
        'user_name',
        'destination_state',
        'destination_city',
        'planned_date',
        'noofpeople'
    ]

    def user_name(self, obj):
        return obj.userdetail.name
    user_name.short_description = "User Name"

    def destination_state(self, obj):
        return obj.destination.state
    destination_state.short_description = "State"

    def destination_city(self, obj):
        return obj.destination.city
    destination_city.short_description = "City"
