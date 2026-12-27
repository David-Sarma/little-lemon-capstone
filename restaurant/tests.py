from django.test import TestCase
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
