# house_management/apps/bills/choices.py
from django.db import models


class BillType(models.TextChoices):
    ELECTRICITY = "electricity", "Electricity"
    GAS = "gas", "Gas"
    WATER = "water", "Water"
    INTERNET = "internet", "Internet"
    MAINTENANCE = "maintenance", "Maintenance"
    OTHER = "other", "Other"


class BillStatus(models.TextChoices):
    DRAFT = "draft", "Draft"
    DUE = "due", "Due"
    PARTIALLY_PAID = "partially_paid", "Partially Paid"
    PAID = "paid", "Paid"
    OVERDUE = "overdue", "Overdue"
    CANCELLED = "cancelled", "Cancelled"
