# house_management/apps/households/models.py
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q

from apps.accounts.models import SoftDeleteModel
from .choices import HouseholdMemberStatus, HouseholdRole, HouseholdStatus
from .validators import validate_cutoff_hour


class Household(SoftDeleteModel):
    flat = models.ForeignKey("properties.Flat", on_delete=models.PROTECT, related_name="households")
    rental_agreement = models.OneToOneField("tenancy.RentalAgreement", on_delete=models.PROTECT, related_name="household", null=True, blank=True)
    name = models.CharField(max_length=150)
    status = models.CharField(max_length=20, choices=HouseholdStatus.choices, default=HouseholdStatus.ACTIVE, db_index=True)
    meal_cutoff_hour = models.PositiveSmallIntegerField(default=22, validators=[validate_cutoff_hour])
    menu_change_cutoff_hour = models.PositiveSmallIntegerField(default=20, validators=[validate_cutoff_hour])

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["flat"], condition=Q(status="active", deleted_at__isnull=True), name="unique_active_household_per_flat"),
        ]
        indexes = [models.Index(fields=["flat", "status"])]

    def __str__(self):
        return f"{self.name} - {self.flat}"


class HouseholdMember(SoftDeleteModel):
    household = models.ForeignKey("households.Household", on_delete=models.PROTECT, related_name="members")
    user = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="household_memberships")
    role = models.CharField(max_length=40, choices=HouseholdRole.choices, default=HouseholdRole.MEMBER, db_index=True)
    status = models.CharField(max_length=20, choices=HouseholdMemberStatus.choices, default=HouseholdMemberStatus.ACTIVE, db_index=True)
    joined_at = models.DateField()
    left_at = models.DateField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["household", "user"], condition=Q(status="active", deleted_at__isnull=True), name="unique_active_user_per_household"),
        ]
        indexes = [models.Index(fields=["household", "status"]), models.Index(fields=["user", "status"]), models.Index(fields=["role"])]

    def clean(self):
        if self.left_at and self.left_at < self.joined_at:
            raise ValidationError("left_at cannot be before joined_at.")

    def __str__(self):
        return f"{self.user} - {self.household}"


class HouseholdManager(SoftDeleteModel):
    household = models.ForeignKey("households.Household", on_delete=models.PROTECT, related_name="managers")
    member = models.OneToOneField("households.HouseholdMember", on_delete=models.PROTECT, related_name="manager_profile")
    assigned_by = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="assigned_household_managers", null=True, blank=True)
    is_active = models.BooleanField(default=True, db_index=True)
    started_at = models.DateField()
    ended_at = models.DateField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["household", "member"], condition=Q(is_active=True, deleted_at__isnull=True), name="unique_active_manager_member_per_household"),
        ]
        indexes = [models.Index(fields=["household", "is_active"])]

    def clean(self):
        if self.member_id and self.household_id and self.member.household_id != self.household_id:
            raise ValidationError("Household managers must belong to the same household.")
        if self.member_id and self.member.status != HouseholdMemberStatus.ACTIVE:
            raise ValidationError("Manager must be an active household member.")
        if self.is_active:
            qs = HouseholdManager.all_objects.filter(household=self.household, is_active=True, deleted_at__isnull=True)
            if self.pk:
                qs = qs.exclude(pk=self.pk)
            if qs.count() >= 3:
                raise ValidationError("A household can have maximum 3 active managers.")
        if self.ended_at and self.ended_at < self.started_at:
            raise ValidationError("ended_at cannot be before started_at.")

    def __str__(self):
        return f"Manager {self.member.user} - {self.household}"
