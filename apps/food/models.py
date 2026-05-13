# house_management/apps/food/models.py
from datetime import datetime, time, timedelta

from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q
from django.utils import timezone

from apps.accounts.models import SoftDeleteModel, TimeStampedModel
from .choices import MealOptStatus, MealType, ProductUnit
from .validators import validate_positive_quantity


class Product(SoftDeleteModel):
    name = models.CharField(max_length=150)
    unit = models.CharField(max_length=20, choices=ProductUnit.choices)
    default_unit_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["name", "unit"], condition=Q(deleted_at__isnull=True), name="unique_active_product_unit")]
        indexes = [models.Index(fields=["name", "unit"])]

    def __str__(self):
        return f"{self.name} ({self.unit})"


class FoodPurchase(SoftDeleteModel):
    household = models.ForeignKey("households.Household", on_delete=models.PROTECT, related_name="food_purchases")
    product = models.ForeignKey("food.Product", on_delete=models.PROTECT, related_name="purchases")
    purchased_by = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="food_purchases")
    quantity = models.DecimalField(max_digits=12, decimal_places=3, validators=[validate_positive_quantity])
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    purchased_at = models.DateTimeField(default=timezone.now, db_index=True)
    note = models.TextField(blank=True)

    class Meta:
        constraints = [models.CheckConstraint(check=Q(quantity__gt=0) & Q(unit_price__gte=0), name="food_purchase_amounts_valid")]
        indexes = [models.Index(fields=["household", "purchased_at"]), models.Index(fields=["product"])]

    @property
    def total_price(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return f"{self.product} x {self.quantity}"


class MealSchedule(SoftDeleteModel):
    household = models.ForeignKey("households.Household", on_delete=models.PROTECT, related_name="meal_schedules")
    meal_date = models.DateField(db_index=True)
    meal_type = models.CharField(max_length=20, choices=MealType.choices, db_index=True)
    menu = models.TextField()
    menu_updated_by = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="updated_menus", null=True, blank=True)
    menu_updated_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["household", "meal_date", "meal_type"], condition=Q(deleted_at__isnull=True), name="unique_meal_schedule_household_date_type")]
        indexes = [models.Index(fields=["household", "meal_date", "meal_type"])]

    def _cutoff_datetime(self):
        cutoff_date = self.meal_date - timedelta(days=1)
        naive = datetime.combine(cutoff_date, time(hour=self.household.menu_change_cutoff_hour))
        return timezone.make_aware(naive, timezone.get_current_timezone())

    def clean(self):
        if self.pk and timezone.now() > self._cutoff_datetime():
            old = MealSchedule.objects.get(pk=self.pk)
            if old.menu != self.menu:
                raise ValidationError("Menu changes are not allowed after the cut-off time.")

    def __str__(self):
        return f"{self.meal_type} on {self.meal_date} - {self.household}"


class MealOptIn(SoftDeleteModel):
    schedule = models.ForeignKey("food.MealSchedule", on_delete=models.PROTECT, related_name="opt_ins")
    member = models.ForeignKey("households.HouseholdMember", on_delete=models.PROTECT, related_name="meal_opt_ins")
    status = models.CharField(max_length=20, choices=MealOptStatus.choices, default=MealOptStatus.OPTED_IN, db_index=True)
    quantity = models.DecimalField(max_digits=8, decimal_places=2, default=1, validators=[validate_positive_quantity])
    changed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["schedule", "member"], condition=Q(deleted_at__isnull=True), name="unique_meal_opt_in_member_schedule")]
        indexes = [models.Index(fields=["schedule", "status"]), models.Index(fields=["member", "status"])]

    def _cutoff_datetime(self):
        cutoff_date = self.schedule.meal_date - timedelta(days=1)
        naive = datetime.combine(cutoff_date, time(hour=self.schedule.household.meal_cutoff_hour))
        return timezone.make_aware(naive, timezone.get_current_timezone())

    def clean(self):
        if self.member_id and self.schedule_id and self.member.household_id != self.schedule.household_id:
            raise ValidationError("Meal member must belong to schedule household.")
        if timezone.now() > self._cutoff_datetime():
            raise ValidationError("Meal opt-in changes are not allowed after the cut-off time.")

    def __str__(self):
        return f"{self.member} {self.status} for {self.schedule}"


class MealCost(TimeStampedModel):
    schedule = models.OneToOneField("food.MealSchedule", on_delete=models.PROTECT, related_name="cost")
    total_cost = models.DecimalField(max_digits=12, decimal_places=2)
    cost_per_unit = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        constraints = [models.CheckConstraint(check=Q(total_cost__gte=0) & Q(cost_per_unit__gte=0), name="meal_cost_non_negative")]

    def __str__(self):
        return f"Cost for {self.schedule}"
