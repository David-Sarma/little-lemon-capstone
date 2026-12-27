from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
import json

from rest_framework import generics
from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer


def home(request):
    return HttpResponse("<h1>Welcome to Little Lemon Restaurant!</h1>")


class MenuView(generics.ListCreateAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer


class BookingView(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer


@csrf_exempt
def register(request):
    if request.method == "POST":
        data = json.loads(request.body)
        if User.objects.filter(username=data["username"]).exists():
            return JsonResponse({"error": "Username already exists"}, status=400)

        user = User.objects.create_user(
            username=data["username"],
            password=data["password"]
        )
        return JsonResponse({"message": "Registration successful"})

    return JsonResponse({"error": "POST method required"}, status=405)


@csrf_exempt
def login(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user = authenticate(
            username=data["username"],
            password=data["password"]
        )

        if user:
            return JsonResponse({"message": "Login successful"})

        return JsonResponse({"error": "Invalid username or password"}, status=401)

    return JsonResponse({"error": "POST method required"}, status=405)