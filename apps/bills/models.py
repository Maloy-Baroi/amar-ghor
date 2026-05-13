# house_management/apps/bills/models.py
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q

from apps.accounts.models import SoftDeleteModel
from apps.households.choices import HouseholdMemberStatus
from .choices import BillStatus, BillType


class Bill(SoftDeleteModel):
    household = models.ForeignKey("households.Household", on_delete=models.PROTECT, related_name="bills")
    bill_type = models.CharField(max_length=30, choices=BillType.choices, db_index=True)
    title = models.CharField(max_length=150)
    billing_month = models.PositiveSmallIntegerField()
    billing_year = models.PositiveIntegerField()
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=BillStatus.choices, default=BillStatus.DRAFT, db_index=True)
    paid_by_user = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="paid_bills", null=True, blank=True)
    paid_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(check=Q(amount__gte=0), name="bill_amount_non_negative"),
            models.CheckConstraint(check=Q(billing_month__gte=1) & Q(billing_month__lte=12), name="bill_month_valid"),
        ]
        indexes = [models.Index(fields=["household", "billing_year", "billing_month"]), models.Index(fields=["status", "due_date"]), models.Index(fields=["bill_type"])]

    def clean(self):
        if self.paid_by_user_id:
            is_active_manager = self.household.managers.filter(member__user=self.paid_by_user, member__status=HouseholdMemberStatus.ACTIVE, is_active=True).exists()
            if not is_active_manager:
                raise ValidationError("Bill paid_by_user must be an active manager of the household.")

    def __str__(self):
        return f"{self.title} - {self.household}"


class BillSplit(SoftDeleteModel):
    bill = models.ForeignKey("bills.Bill", on_delete=models.PROTECT, related_name="splits")
    member = models.ForeignKey("households.HouseholdMember", on_delete=models.PROTECT, related_name="bill_splits")
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    is_paid = models.BooleanField(default=False)
    paid_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["bill", "member"], condition=Q(deleted_at__isnull=True), name="unique_bill_split_per_member"),
            models.CheckConstraint(check=Q(amount__gte=0), name="bill_split_amount_non_negative"),
        ]
        indexes = [models.Index(fields=["bill", "is_paid"]), models.Index(fields=["member", "is_paid"])]

    def clean(self):
        if self.member_id and self.bill_id and self.member.household_id != self.bill.household_id:
            raise ValidationError("Bill split member must belong to bill household.")

    def __str__(self):
        return f"{self.member} owes {self.amount} for {self.bill}"
