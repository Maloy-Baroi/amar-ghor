# house_management/apps/notifications/tests.py
from django.test import TestCase


class NotificationsSmokeTests(TestCase):
    def test_notifications_app_loads(self):
        self.assertTrue(True)
