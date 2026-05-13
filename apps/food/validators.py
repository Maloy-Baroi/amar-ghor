# house_management/apps/food/validators.py
from django.core.exceptions import ValidationError


def validate_positive_quantity(value):
    if value is not None and value <= 0:
        raise ValidationError("Quantity must be greater than zero.")
