# house_management/apps/accounts/validators.py
import re

from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator


phone_validator = RegexValidator(
    regex=r"^\+?[0-9]{7,20}$",
    message="Enter a valid phone number containing 7 to 20 digits.",
)


def validate_nid(value):
    if value and not re.fullmatch(r"[0-9]{10}|[0-9]{13}|[0-9]{17}", value):
        raise ValidationError("NID must be 10, 13, or 17 digits.")


def validate_passport(value):
    if value and not re.fullmatch(r"[A-Z0-9]{6,20}", value.upper()):
        raise ValidationError("Enter a valid passport number.")
