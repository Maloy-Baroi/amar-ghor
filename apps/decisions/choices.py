# house_management/apps/decisions/choices.py
from django.db import models


class DecisionStatus(models.TextChoices):
    DRAFT = "draft", "Draft"
    OPEN = "open", "Open"
    APPROVED = "approved", "Approved"
    REJECTED = "rejected", "Rejected"
    TOSS_REQUIRED = "toss_required", "Toss Required"
    OWNER_OVERRIDE = "owner_override", "Owner Override"
    CANCELLED = "cancelled", "Cancelled"


class VoteChoice(models.TextChoices):
    APPROVE = "approve", "Approve"
    REJECT = "reject", "Reject"
    ABSTAIN = "abstain", "Abstain"


class DecisionType(models.TextChoices):
    EXPENSE = "expense", "Expense"
    MENU = "menu", "Menu"
    SERVICE = "service", "Service"
    MANAGER_CHANGE = "manager_change", "Manager Change"
    GENERAL = "general", "General"
