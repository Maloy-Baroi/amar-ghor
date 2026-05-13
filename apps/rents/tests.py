# house_management/apps/rents/tests.py
from django.test import TestCase


class RentSmokeTests(TestCase):
    def test_rent_app_loads(self):
        self.assertTrue(True)
