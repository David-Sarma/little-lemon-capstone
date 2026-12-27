from django.urls import path
from .views import home, MenuView, BookingView, register, login

urlpatterns = [
    path('', home, name='home'),
    path('api/menu/', MenuView.as_view(), name='menu'),
    path('api/bookings/', BookingView.as_view(), name='bookings'),
    path('api/registration/', register, name='registration'),
    path('api/login/', login, name='login'),
]