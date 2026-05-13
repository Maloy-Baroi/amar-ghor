# house_management/apps/decisions/models.py
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q
from django.utils import timezone

from apps.accounts.models import SoftDeleteModel
from .choices import DecisionStatus, DecisionType, VoteChoice


class ManagerDecision(SoftDeleteModel):
    household = models.ForeignKey("households.Household", on_delete=models.PROTECT, related_name="decisions")
    created_by = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="created_decisions")
    title = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    decision_type = models.CharField(max_length=30, choices=DecisionType.choices, default=DecisionType.GENERAL, db_index=True)
    status = models.CharField(max_length=30, choices=DecisionStatus.choices, default=DecisionStatus.DRAFT, db_index=True)
    majority_required = models.PositiveSmallIntegerField(default=2)
    opened_at = models.DateTimeField(null=True, blank=True)
    closed_at = models.DateTimeField(null=True, blank=True)
    owner_override_by = models.ForeignKey("accounts.User", on_delete=models.PROTECT, related_name="owner_overridden_decisions", null=True, blank=True)
    owner_override_reason = models.TextField(blank=True)

    class Meta:
        indexes = [models.Index(fields=["household", "status"]), models.Index(fields=["decision_type", "status"])]

    def clean(self):
        if self.majority_required < 1:
            raise ValidationError("majority_required must be at least 1.")
        if self.closed_at and self.opened_at and self.closed_at < self.opened_at:
            raise ValidationError("closed_at cannot be before opened_at.")
        if self.status == DecisionStatus.OWNER_OVERRIDE and not self.owner_override_by_id:
            raise ValidationError("owner_override_by is required for owner override decisions.")

    def __str__(self):
        return f"{self.title} - {self.household}"


class ManagerVote(SoftDeleteModel):
    decision = models.ForeignKey("decisions.ManagerDecision", on_delete=models.PROTECT, related_name="votes")
    manager = models.ForeignKey("households.HouseholdManager", on_delete=models.PROTECT, related_name="votes")
    choice = models.CharField(max_length=20, choices=VoteChoice.choices)
    reason = models.TextField(blank=True)
    voted_at = models.DateTimeField(default=timezone.now)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["decision", "manager"], condition=Q(deleted_at__isnull=True), name="unique_vote_per_manager_decision")]
        indexes = [models.Index(fields=["decision", "choice"])]

    def clean(self):
        if self.decision_id and self.manager_id:
            if self.manager.household_id != self.decision.household_id:
                raise ValidationError("Manager vote must belong to the same household as decision.")
            if not self.manager.is_active:
                raise ValidationError("Only active managers can vote.")

    def __str__(self):
        return f"{self.manager} voted {self.choice}"
