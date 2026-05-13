# house_management/apps/households/validators.py
from django.core.exceptions import ValidationError


def validate_cutoff_hour(value):
    if value < 0 or value > 23:
        raise ValidationError("Cut-off hour must be between 0 and 23.")
