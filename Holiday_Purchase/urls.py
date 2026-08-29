from django.urls import path
from . import views, adminviews

app_name = 'Holiday_Purchase'

urlpatterns = [
    path("", views.index, name="home"),
    path("favorite", views.favorite, name="favorite"),
    path("mycart", views.mycart, name = 'mycart'),
    path("countries", views.countries, name = 'countries'),
    path("login", views.login, name='login'),
    path('signup', views.signup, name='signup'),
    path('logout',views.logout, name = 'logout'),
    path("profile", views.profile, name='profile'),
    path('filter-by-cilmate/<int:id>/<str:weather>', views.filterbyclimate, name='filterbyclimate'),
    path('resetpassword', views.resetpassword, name= 'resetpassword'),
    path('profile/update-name', views.update_name, name='update_name'),
    path('profile/update-email', views.update_email, name='update_email'),
    path('profile/upload-profile', views.upload_profile, name = 'upload_profile'),
    path('booking/destination/<int:id>', views.bookdestination, name ="bookdestination"),
    path('topratedplaces', views.topratedplaces, name= 'topratedplaces'),
    # ADMIN PAGES
        path("userbookings", adminviews.bookings, name='bookings'),
        path('createplaces', adminviews.createplaces, name = 'createplaces'),
        path('users', adminviews.users, name = 'users'),
]