# house_management/apps/properties/validators.py
from django.core.exceptions import ValidationError


def validate_positive_decimal(value):
    if value is not None and value <= 0:
        raise ValidationError("Value must be greater than zero.")


def validate_non_negative_decimal(value):
    if value is not None and value < 0:
        raise ValidationError("Value cannot be negative.")
