# house_management/apps/payments/choices.py
from django.db import models


class PaymentMethod(models.TextChoices):
    CASH = "cash", "Cash"
    BANK = "bank", "Bank"
    BKASH = "bkash", "bKash"
    NAGAD = "nagad", "Nagad"
    CARD = "card", "Card"
    OTHER = "other", "Other"


class PaymentStatus(models.TextChoices):
    PENDING = "pending", "Pending"
    COMPLETED = "completed", "Completed"
    FAILED = "failed", "Failed"
    REFUNDED = "refunded", "Refunded"
    CANCELLED = "cancelled", "Cancelled"


class ReferenceType(models.TextChoices):
    RENT = "rent", "Rent"
    RENT_SPLIT = "rent_split", "Rent Split"
    BILL = "bill", "Bill"
    BILL_SPLIT = "bill_split", "Bill Split"
    FOOD = "food", "Food"
    SERVICE = "service", "Service"
    DUE = "due", "Due"
    OTHER = "other", "Other"


class DueStatus(models.TextChoices):
    OPEN = "open", "Open"
    PARTIALLY_PAID = "partially_paid", "Partially Paid"
    PAID = "paid", "Paid"
    WAIVED = "waived", "Waived"
    CANCELLED = "cancelled", "Cancelled"
