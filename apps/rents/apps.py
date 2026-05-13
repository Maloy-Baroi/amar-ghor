# house_management/apps/rents/apps.py
from django.apps import AppConfig


class RentsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.rents"
    label = "rents"
