# house_management/apps/services/models.py
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q

from apps.accounts.models import SoftDeleteModel
from .choices import ServicePriority, ServiceRequestStatus, ServiceType


class ServiceProvider(SoftDeleteModel):
    user = models.OneToOneField("accounts.User", on_delete=models.PROTECT, related_name="service_provider_profile")
    service_type = models.CharField(max_length=30, choices=ServiceType.choices, db_index=True)
    company_name = models.CharField(max_length=150, blank=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    is_active = models.BooleanField(default=True, db_index=True)

    class Meta:
        indexes = [models.Index(fields=["service_type", "is_active"])]

    def clean(self):
        if self.rating is not None and (self.rating < 0 or self.rating > 5):
            raise ValidationError("Rating must be between 0 and 5.")

    def __str__(self):
        return self.company_name or str(self.user)


class ServiceRequest(SoftDeleteModel):
    household = models.ForeignKey("households.Household", on_delete=models.PROTECT, related_name="service_requests")
    requested_by = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="service_requests")
    provider = models.ForeignKey("services.ServiceProvider", on_delete=models.PROTECT, related_name="requests", null=True, blank=True)
    service_type = models.CharField(max_length=30, choices=ServiceType.choices, db_index=True)
    priority = models.CharField(max_length=20, choices=ServicePriority.choices, default=ServicePriority.MEDIUM, db_index=True)
    status = models.CharField(max_length=20, choices=ServiceRequestStatus.choices, default=ServiceRequestStatus.OPEN, db_index=True)
    title = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    estimated_cost = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    final_cost = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    scheduled_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [models.CheckConstraint(check=(Q(estimated_cost__isnull=True) | Q(estimated_cost__gte=0)) & (Q(final_cost__isnull=True) | Q(final_cost__gte=0)), name="service_costs_non_negative")]
        indexes = [models.Index(fields=["household", "status"]), models.Index(fields=["service_type", "priority", "status"])]

    def clean(self):
        if self.completed_at and self.scheduled_at and self.completed_at < self.scheduled_at:
            raise ValidationError("completed_at cannot be before scheduled_at.")
        if self.status == ServiceRequestStatus.COMPLETED and not self.completed_at:
            raise ValidationError("completed_at is required for completed services.")

    def __str__(self):
        return f"{self.title} - {self.household}"
