# house_management/apps/rents/models.py
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q, Sum

from apps.accounts.models import SoftDeleteModel
from .choices import RentCycleStatus, RentSplitStatus


class RentCycle(SoftDeleteModel):
    household = models.ForeignKey("households.Household", on_delete=models.PROTECT, related_name="rent_cycles")
    rental_agreement = models.ForeignKey("tenancy.RentalAgreement", on_delete=models.PROTECT, related_name="rent_cycles")
    month = models.PositiveSmallIntegerField()
    year = models.PositiveIntegerField()
    base_rent = models.DecimalField(max_digits=12, decimal_places=2)
    service_charge = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    discount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=RentCycleStatus.choices, default=RentCycleStatus.DRAFT, db_index=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["household", "month", "year"], condition=Q(deleted_at__isnull=True), name="unique_rent_cycle_per_household_month"),
            models.CheckConstraint(check=Q(month__gte=1) & Q(month__lte=12), name="rent_cycle_month_valid"),
            models.CheckConstraint(check=Q(base_rent__gte=0) & Q(service_charge__gte=0) & Q(discount__gte=0), name="rent_cycle_amounts_non_negative"),
        ]
        indexes = [models.Index(fields=["household", "year", "month"]), models.Index(fields=["status", "due_date"])]

    @property
    def total_amount(self):
        return self.base_rent + self.service_charge - self.discount

    def clean(self):
        if self.total_amount < Decimal("0.00"):
            raise ValidationError("Total rent cannot be negative.")

    def __str__(self):
        return f"Rent {self.month}/{self.year} - {self.household}"


class RentSplit(SoftDeleteModel):
    rent_cycle = models.ForeignKey("rents.RentCycle", on_delete=models.PROTECT, related_name="splits")
    member = models.ForeignKey("households.HouseholdMember", on_delete=models.PROTECT, related_name="rent_splits")
    percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=RentSplitStatus.choices, default=RentSplitStatus.PENDING, db_index=True)
    paid_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["rent_cycle", "member"], condition=Q(deleted_at__isnull=True), name="unique_rent_split_per_member_cycle"),
            models.CheckConstraint(check=Q(amount__gte=0), name="rent_split_amount_non_negative"),
        ]
        indexes = [models.Index(fields=["rent_cycle", "status"]), models.Index(fields=["member", "status"])]

    def clean(self):
        if self.member_id and self.rent_cycle_id and self.member.household_id != self.rent_cycle.household_id:
            raise ValidationError("Rent split member must belong to rent cycle household.")
        if self.percentage is not None and (self.percentage <= 0 or self.percentage > 100):
            raise ValidationError("Percentage must be between 0 and 100.")

    def __str__(self):
        return f"{self.member} rent split {self.amount}"
