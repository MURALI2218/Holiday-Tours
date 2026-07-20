from django.urls import path
from . import views, adminviews

app_name = 'Holiday_Purchase'

urlpatterns = [
    path("", views.index, name="home"),
    path("favorite", views.favorite, name="favorite"),
    path("mycart", views.mycart, name = 'mycart'),
    path("countries", views.countries, name = 'countries'),
    path("login", views.login, name='login'),
    path("profile", views.profile, name='profile'),
    path("userbookings", adminviews.bookings, name='bookings'),
    path('createplaces', adminviews.createplaces, name = 'createplaces'),
    path('users', adminviews.users, name = 'users'),
]