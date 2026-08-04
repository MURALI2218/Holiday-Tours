from django.urls import path

from . import views

app_name  = 'apiforholidaytours'

urlpatterns = [
    path('bookings/', views.users, name='users'),
    path('booking/<int:id>/', views.bookingdetail, name='bookingdetsil')
]
