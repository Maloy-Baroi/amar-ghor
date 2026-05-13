# house_management/apps/ownership/models.py
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q, Sum

from apps.accounts.models import SoftDeleteModel
from .choices import OwnershipScopeType, OwnershipStatus


class Ownership(SoftDeleteModel):
    owner = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="ownerships")
    scope_type = models.CharField(max_length=20, choices=OwnershipScopeType.choices, db_index=True)
    scope_id = models.PositiveBigIntegerField(db_index=True)
    share_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    status = models.CharField(max_length=20, choices=OwnershipStatus.choices, default=OwnershipStatus.ACTIVE, db_index=True)
    started_at = models.DateField()
    ended_at = models.DateField(null=True, blank=True)
    document_number = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(check=Q(share_percentage__gt=0) & Q(share_percentage__lte=100), name="ownership_share_between_0_and_100"),
            models.UniqueConstraint(fields=["owner", "scope_type", "scope_id", "started_at"], condition=Q(deleted_at__isnull=True), name="unique_active_owner_scope_start"),
        ]
        indexes = [models.Index(fields=["scope_type", "scope_id", "status"]), models.Index(fields=["owner", "status"])]

    def clean(self):
        if self.ended_at and self.ended_at < self.started_at:
            raise ValidationError("ended_at cannot be before started_at.")
        if self.status == OwnershipStatus.ACTIVE:
            qs = Ownership.all_objects.filter(scope_type=self.scope_type, scope_id=self.scope_id, status=OwnershipStatus.ACTIVE, deleted_at__isnull=True)
            if self.pk:
                qs = qs.exclude(pk=self.pk)
            current_total = qs.aggregate(total=Sum("share_percentage"))["total"] or Decimal("0")
            if current_total + self.share_percentage > Decimal("100.00"):
                raise ValidationError("Active ownership share per scope cannot exceed 100%.")

    def __str__(self):
        return f"{self.owner} owns {self.share_percentage}% of {self.scope_type}:{self.scope_id}"


class OwnershipTransfer(SoftDeleteModel):
    from_owner = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="ownership_transfers_from")
    to_owner = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="ownership_transfers_to")
    ownership = models.ForeignKey("ownership.Ownership", on_delete=models.PROTECT, related_name="transfers")
    share_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    transferred_at = models.DateField()
    document_number = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        constraints = [models.CheckConstraint(check=Q(share_percentage__gt=0) & Q(share_percentage__lte=100), name="transfer_share_between_0_and_100")]
        indexes = [models.Index(fields=["ownership", "transferred_at"])]

    def clean(self):
        if self.from_owner_id == self.to_owner_id:
            raise ValidationError("from_owner and to_owner cannot be the same.")
        if self.share_percentage > self.ownership.share_percentage:
            raise ValidationError("Transferred share cannot exceed source ownership share.")

    def __str__(self):
        return f"{self.share_percentage}% from {self.from_owner} to {self.to_owner}"
