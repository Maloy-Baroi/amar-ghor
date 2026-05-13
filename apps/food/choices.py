# house_management/apps/food/choices.py
from django.db import models


class MealType(models.TextChoices):
    BREAKFAST = "breakfast", "Breakfast"
    LUNCH = "lunch", "Lunch"
    DINNER = "dinner", "Dinner"


class MealOptStatus(models.TextChoices):
    OPTED_IN = "opted_in", "Opted In"
    OPTED_OUT = "opted_out", "Opted Out"


class ProductUnit(models.TextChoices):
    KG = "kg", "Kilogram"
    GRAM = "gram", "Gram"
    LITER = "liter", "Liter"
    PIECE = "piece", "Piece"
    PACKET = "packet", "Packet"
