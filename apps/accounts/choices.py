# house_management/apps/accounts/choices.py
from django.db import models


class UserType(models.TextChoices):
    OWNER = "owner", "Owner"
    TENANT = "tenant", "Tenant"
    MANAGER = "manager", "Manager"
    STAFF = "staff", "Staff"
    SERVICE_PROVIDER = "service_provider", "Service Provider"


class Gender(models.TextChoices):
    MALE = "male", "Male"
    FEMALE = "female", "Female"
    OTHER = "other", "Other"
    PREFER_NOT_TO_SAY = "prefer_not_to_say", "Prefer not to say"


class AddressType(models.TextChoices):
    PRESENT = "present", "Present"
    PERMANENT = "permanent", "Permanent"
    OFFICE = "office", "Office"
    PROPERTY = "property", "Property"


class VerificationStatus(models.TextChoices):
    UNVERIFIED = "unverified", "Unverified"
    PENDING = "pending", "Pending"
    VERIFIED = "verified", "Verified"
    REJECTED = "rejected", "Rejected"
