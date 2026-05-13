# house_management/apps/payments/models.py
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q

from apps.accounts.models import SoftDeleteModel
from .choices import DueStatus, PaymentMethod, PaymentStatus, ReferenceType


class Due(SoftDeleteModel):
    user = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="dues")
    household = models.ForeignKey("households.Household", on_delete=models.PROTECT, related_name="dues", null=True, blank=True)
    reference_type = models.CharField(max_length=30, choices=ReferenceType.choices, db_index=True)
    reference_id = models.PositiveBigIntegerField(db_index=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    paid_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    due_date = models.DateField(db_index=True)
    status = models.CharField(max_length=20, choices=DueStatus.choices, default=DueStatus.OPEN, db_index=True)
    notes = models.TextField(blank=True)

    class Meta:
        constraints = [models.CheckConstraint(check=Q(amount__gte=0) & Q(paid_amount__gte=0), name="due_amounts_non_negative")]
        indexes = [models.Index(fields=["user", "status"]), models.Index(fields=["reference_type", "reference_id"])]

    def clean(self):
        if self.paid_amount > self.amount:
            raise ValidationError("paid_amount cannot exceed amount.")

    def __str__(self):
        return f"Due {self.amount} for {self.user}"


class Payment(SoftDeleteModel):
    payer = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="payments_made")
    receiver = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="payments_received", null=True, blank=True)
    household = models.ForeignKey("households.Household", on_delete=models.PROTECT, related_name="payments", null=True, blank=True)
    reference_type = models.CharField(max_length=30, choices=ReferenceType.choices, db_index=True)
    reference_id = models.PositiveBigIntegerField(db_index=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    method = models.CharField(max_length=20, choices=PaymentMethod.choices, db_index=True)
    status = models.CharField(max_length=20, choices=PaymentStatus.choices, default=PaymentStatus.PENDING, db_index=True)
    transaction_id = models.CharField(max_length=120, unique=True, null=True, blank=True)
    paid_at = models.DateTimeField(null=True, blank=True)
    note = models.TextField(blank=True)

    class Meta:
        constraints = [models.CheckConstraint(check=Q(amount__gt=0), name="payment_amount_positive")]
        indexes = [models.Index(fields=["payer", "status"]), models.Index(fields=["reference_type", "reference_id"]), models.Index(fields=["method", "status"])]

    def clean(self):
        if self.payer_id and self.receiver_id and self.payer_id == self.receiver_id:
            raise ValidationError("payer and receiver cannot be the same user.")

    def __str__(self):
        return f"Payment {self.amount} by {self.payer}"


class PaymentAllocation(SoftDeleteModel):
    payment = models.ForeignKey("payments.Payment", on_delete=models.PROTECT, related_name="allocations")
    due = models.ForeignKey("payments.Due", on_delete=models.PROTECT, related_name="allocations")
    amount = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["payment", "due"], condition=Q(deleted_at__isnull=True), name="unique_payment_due_allocation"),
            models.CheckConstraint(check=Q(amount__gt=0), name="payment_allocation_amount_positive"),
        ]

    def clean(self):
        if self.amount > self.payment.amount:
            raise ValidationError("Allocation cannot exceed payment amount.")
        if self.amount > self.due.amount - self.due.paid_amount:
            raise ValidationError("Allocation cannot exceed remaining due amount.")

    def __str__(self):
        return f"{self.amount} from {self.payment} to {self.due}"
