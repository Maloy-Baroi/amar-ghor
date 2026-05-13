# house_management/apps/tenancy/models.py
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q

from apps.accounts.models import SoftDeleteModel
from .choices import RentalAgreementStatus, TenantStatus


class RentalAgreement(SoftDeleteModel):
    flat = models.ForeignKey("properties.Flat", on_delete=models.PROTECT, related_name="rental_agreements")
    primary_tenant = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="primary_rental_agreements")
    agreement_number = models.CharField(max_length=80, unique=True)
    status = models.CharField(max_length=20, choices=RentalAgreementStatus.choices, default=RentalAgreementStatus.DRAFT, db_index=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    monthly_rent = models.DecimalField(max_digits=12, decimal_places=2)
    security_deposit = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    notice_period_days = models.PositiveIntegerField(default=30)
    terms = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(check=Q(monthly_rent__gte=0), name="rental_agreement_monthly_rent_non_negative"),
            models.CheckConstraint(check=Q(security_deposit__gte=0), name="rental_agreement_deposit_non_negative"),
            models.UniqueConstraint(fields=["flat"], condition=Q(status="active", deleted_at__isnull=True), name="one_active_rental_agreement_per_flat"),
        ]
        indexes = [models.Index(fields=["flat", "status"]), models.Index(fields=["primary_tenant", "status"])]

    def clean(self):
        if self.end_date and self.end_date < self.start_date:
            raise ValidationError("end_date cannot be before start_date.")

    def __str__(self):
        return f"Agreement {self.agreement_number} - {self.flat}"


class AgreementTenant(SoftDeleteModel):
    agreement = models.ForeignKey("tenancy.RentalAgreement", on_delete=models.PROTECT, related_name="tenants")
    user = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="agreement_memberships")
    status = models.CharField(max_length=20, choices=TenantStatus.choices, default=TenantStatus.ACTIVE, db_index=True)
    joined_at = models.DateField()
    left_at = models.DateField(null=True, blank=True)
    is_primary = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["agreement", "user"], condition=Q(deleted_at__isnull=True), name="unique_active_user_per_agreement"),
            models.UniqueConstraint(fields=["agreement"], condition=Q(is_primary=True, deleted_at__isnull=True), name="unique_primary_tenant_per_agreement"),
        ]
        indexes = [models.Index(fields=["agreement", "status"]), models.Index(fields=["user", "status"])]

    def clean(self):
        if self.left_at and self.left_at < self.joined_at:
            raise ValidationError("left_at cannot be before joined_at.")

    def __str__(self):
        return f"{self.user} in {self.agreement}"
