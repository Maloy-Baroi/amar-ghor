# house_management/apps/accounts/tests.py
from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import UserProfile

User = get_user_model()


class UserTests(TestCase):
    def test_custom_user_creation(self):
        user = User.objects.create_user(email="user@example.com", password="password123")
        self.assertEqual(user.email, "user@example.com")
        self.assertTrue(user.check_password("password123"))

    def test_profile_auto_creation(self):
        user = User.objects.create_user(email="profile@example.com", password="password123")
        self.assertTrue(UserProfile.objects.filter(user=user).exists())
