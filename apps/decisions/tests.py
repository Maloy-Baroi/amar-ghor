# house_management/apps/decisions/tests.py
from django.test import TestCase
from django.utils import timezone

from apps.accounts.models import Address, User
from apps.households.models import Household, HouseholdManager, HouseholdMember
from apps.properties.models import Building, Flat, Floor, Plot
from .choices import DecisionStatus, VoteChoice
from .models import ManagerDecision, ManagerVote
from .services import DecisionService


class DecisionTests(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(email="d1@example.com", password="password123")
        self.user2 = User.objects.create_user(email="d2@example.com", password="password123")
        address = Address.objects.create(line_1="Line 1", city="Dhaka")
        plot = Plot.objects.create(name="Plot", code="P1", address=address, area_size=100)
        building = Building.objects.create(plot=plot, name="Building", code="B1", total_floors=1)
        floor = Floor.objects.create(building=building, floor_number=1)
        flat = Flat.objects.create(floor=floor, flat_number="A1", size_sqft=500)
        self.household = Household.objects.create(flat=flat, name="HH1", status="active")
        m1 = HouseholdMember.objects.create(household=self.household, user=self.user1, role="manager", status="active", joined_at=timezone.now().date())
        m2 = HouseholdMember.objects.create(household=self.household, user=self.user2, role="manager", status="active", joined_at=timezone.now().date())
        self.hm1 = HouseholdManager.objects.create(household=self.household, member=m1, started_at=timezone.now().date())
        self.hm2 = HouseholdManager.objects.create(household=self.household, member=m2, started_at=timezone.now().date())

    def test_decision_majority_approval_rejection(self):
        decision = ManagerDecision.objects.create(household=self.household, created_by=self.user1, title="Test", majority_required=2, status="open")
        DecisionService.cast_vote(decision, self.hm1, VoteChoice.APPROVE)
        DecisionService.cast_vote(decision, self.hm2, VoteChoice.APPROVE)
        decision.refresh_from_db()
        self.assertEqual(decision.status, DecisionStatus.APPROVED)

    def test_toss_required(self):
        decision = ManagerDecision.objects.create(household=self.household, created_by=self.user1, title="Test2", majority_required=2, status="open")
        DecisionService.cast_vote(decision, self.hm1, VoteChoice.APPROVE)
        DecisionService.cast_vote(decision, self.hm2, VoteChoice.REJECT)
        decision.refresh_from_db()
        self.assertEqual(decision.status, DecisionStatus.TOSS_REQUIRED)

    def test_owner_override(self):
        decision = ManagerDecision.objects.create(household=self.household, created_by=self.user1, title="Test3", majority_required=2, status="open")
        DecisionService.owner_override(decision, self.user1, "reason")
        decision.refresh_from_db()
        self.assertEqual(decision.status, DecisionStatus.OWNER_OVERRIDE)
