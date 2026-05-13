# house_management/apps/decisions/services.py
import random

from django.db import transaction
from django.utils import timezone

from .choices import DecisionStatus, VoteChoice
from .models import ManagerDecision, ManagerVote


class DecisionService:
    @staticmethod
    @transaction.atomic
    def evaluate(decision: ManagerDecision) -> ManagerDecision:
        votes = decision.votes.filter(deleted_at__isnull=True)
        approve_count = votes.filter(choice=VoteChoice.APPROVE).count()
        reject_count = votes.filter(choice=VoteChoice.REJECT).count()

        if approve_count >= decision.majority_required:
            decision.status = DecisionStatus.APPROVED
            decision.closed_at = decision.closed_at or timezone.now()
        elif reject_count >= decision.majority_required:
            decision.status = DecisionStatus.REJECTED
            decision.closed_at = decision.closed_at or timezone.now()
        elif approve_count == reject_count and approve_count > 0:
            decision.status = DecisionStatus.TOSS_REQUIRED
        else:
            decision.status = DecisionStatus.OPEN

        decision.full_clean()
        decision.save(update_fields=["status", "closed_at", "updated_at"])
        return decision

    @staticmethod
    @transaction.atomic
    def cast_vote(decision: ManagerDecision, manager, choice: str, reason: str = "") -> ManagerVote:
        vote, _ = ManagerVote.objects.update_or_create(
            decision=decision,
            manager=manager,
            defaults={"choice": choice, "reason": reason, "voted_at": timezone.now()},
        )
        vote.full_clean()
        vote.save()
        DecisionService.evaluate(decision)
        return vote

    @staticmethod
    @transaction.atomic
    def resolve_by_toss(decision: ManagerDecision) -> ManagerDecision:
        if decision.status != DecisionStatus.TOSS_REQUIRED:
            return decision
        decision.status = random.choice([DecisionStatus.APPROVED, DecisionStatus.REJECTED])
        decision.closed_at = timezone.now()
        decision.full_clean()
        decision.save(update_fields=["status", "closed_at", "updated_at"])
        return decision

    @staticmethod
    @transaction.atomic
    def owner_override(decision: ManagerDecision, owner, reason: str) -> ManagerDecision:
        decision.status = DecisionStatus.OWNER_OVERRIDE
        decision.owner_override_by = owner
        decision.owner_override_reason = reason
        decision.closed_at = timezone.now()
        decision.full_clean()
        decision.save(update_fields=["status", "owner_override_by", "owner_override_reason", "closed_at", "updated_at"])
        return decision
