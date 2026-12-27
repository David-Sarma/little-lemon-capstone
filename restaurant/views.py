from django.http import HttpResponse
from rest_framework import viewsets
from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer

def home(request):
    return HttpResponse(
        "<h1>Welcome to Little Lemon Restaurant!</h1>"
        "<p>Little Lemon Django Web Application</p>"
    )

class MenuViewSet(viewsets.ModelViewSet):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
