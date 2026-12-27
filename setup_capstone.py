from pathlib import Path
import re

# Update Django settings
p = Path("littlelemon/settings.py")
s = p.read_text()

for app in ["rest_framework", "rest_framework.authtoken", "djoser", "restaurant"]:
    if f"'{app}'" not in s and f'"{app}"' not in s:
        s = s.replace("INSTALLED_APPS = [", f"INSTALLED_APPS = [\n    '{app}',", 1)

# Use MySQL when credentials are supplied; otherwise retain SQLite for local testing.
if "DB_NAME" in s:
    pass
else:
    s += """

# MySQL configuration can be enabled using DB_NAME, DB_USER,
# DB_PASSWORD, DB_HOST and DB_PORT environment variables.
import os
if os.environ.get("DB_NAME"):
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.mysql",
            "NAME": os.environ["DB_NAME"],
            "USER": os.environ.get("DB_USER", "root"),
            "PASSWORD": os.environ.get("DB_PASSWORD", ""),
            "HOST": os.environ.get("DB_HOST", "127.0.0.1"),
            "PORT": os.environ.get("DB_PORT", "3306"),
            "OPTIONS": {"charset": "utf8mb4"},
        }
    }

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.TokenAuthentication",
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",
    ],
}
"""
p.write_text(s)

# Models
Path("restaurant/models.py").write_text('''from django.db import models

class Menu(models.Model):
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.SmallIntegerField()

    def __str__(self):
        return self.title


class Booking(models.Model):
    table = models.SmallIntegerField()
    name = models.CharField(max_length=255)
    no_of_guests = models.SmallIntegerField()
    booking_date = models.DateField()

    def __str__(self):
        return f"{self.name} - Table {self.table}"
''')

# Admin
Path("restaurant/admin.py").write_text('''from django.contrib import admin
from .models import Menu, Booking

admin.site.register(Menu)
admin.site.register(Booking)
''')

# Serializers
Path("restaurant/serializers.py").write_text('''from rest_framework import serializers
from .models import Menu, Booking

class MenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Menu
        fields = "__all__"


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = "__all__"
''')

# API views
Path("restaurant/views.py").write_text('''from django.http import HttpResponse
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
''')

# App URLs
Path("restaurant/urls.py").write_text('''from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import home, MenuViewSet, BookingViewSet

router = DefaultRouter()
router.register(r"menu", MenuViewSet)
router.register(r"bookings", BookingViewSet)

urlpatterns = [
    path("", home, name="home"),
    path("api/", include(router.urls)),
]
''')

# Root URLs
Path("littlelemon/urls.py").write_text('''from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("restaurant.urls")),
    path("auth/", include("djoser.urls")),
    path("auth/", include("djoser.urls.authtoken")),
]
''')

# Basic tests
Path("restaurant/tests.py").write_text('''from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from .models import Menu, Booking

class MenuModelTest(TestCase):
    def test_menu_item_creation(self):
        item = Menu.objects.create(title="Pasta", price=12.50, inventory=10)
        self.assertEqual(str(item), "Pasta")

class HomePageTest(TestCase):
    def test_homepage(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

class MenuAPITest(APITestCase):
    def test_menu_endpoint(self):
        response = self.client.get("/api/menu/")
        self.assertEqual(response.status_code, 200)

class BookingAPITest(APITestCase):
    def test_booking_endpoint(self):
        response = self.client.get("/api/bookings/")
        self.assertEqual(response.status_code, 200)
''')

# App configuration
Path("restaurant/apps.py").write_text('''from django.apps import AppConfig

class RestaurantConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "restaurant"
''')

# Project requirements and README
Path("requirements.txt").write_text(
    "Django\\ndjangorestframework\\ndjoser\\nmysqlclient\\n"
)

Path("README.md").write_text("""# Little Lemon Web Application

Meta Back-End Developer Capstone Project.

## Technologies
- Python
- Django
- Django REST Framework
- MySQL support

## Endpoints
- `/` - Homepage
- `/api/menu/` - Menu API
- `/api/bookings/` - Table booking API
- `/auth/users/` - User registration
- `/auth/token/login/` - Authentication

## Setup
Install dependencies with `pip install -r requirements.txt`.
Run migrations with `python manage.py migrate`.
Start the server with `python manage.py runserver`.
""")

print("Project files updated.")
