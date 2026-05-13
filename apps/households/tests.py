# house_management/apps/households/tests.py
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from apps.accounts.models import Address, User
from apps.properties.models import Building, Flat, Floor, Plot
from .choices import HouseholdMemberStatus
from .models import Household, HouseholdManager, HouseholdMember


class HouseholdTests(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(email="member1@example.com", password="password123")
        self.user2 = User.objects.create_user(email="member2@example.com", password="password123")
        self.user3 = User.objects.create_user(email="member3@example.com", password="password123")
        self.user4 = User.objects.create_user(email="member4@example.com", password="password123")
        address = Address.objects.create(line_1="Line 1", city="Dhaka")
        plot = Plot.objects.create(name="Plot", code="P1", address=address, area_size=100)
        building = Building.objects.create(plot=plot, name="Building", code="B1", total_floors=1)
        floor = Floor.objects.create(building=building, floor_number=1)
        flat = Flat.objects.create(floor=floor, flat_number="A1", size_sqft=500)
        self.household = Household.objects.create(flat=flat, name="HH1", status="active")

    def test_maximum_3_active_managers(self):
        m1 = HouseholdMember.objects.create(household=self.household, user=self.user1, role="manager", status=HouseholdMemberStatus.ACTIVE, joined_at=timezone.now().date())
        m2 = HouseholdMember.objects.create(household=self.household, user=self.user2, role="manager", status=HouseholdMemberStatus.ACTIVE, joined_at=timezone.now().date())
        m3 = HouseholdMember.objects.create(household=self.household, user=self.user3, role="manager", status=HouseholdMemberStatus.ACTIVE, joined_at=timezone.now().date())
        HouseholdManager.objects.create(household=self.household, member=m1, started_at=timezone.now().date())
        HouseholdManager.objects.create(household=self.household, member=m2, started_at=timezone.now().date())
        HouseholdManager.objects.create(household=self.household, member=m3, started_at=timezone.now().date())
        m4 = HouseholdMember.objects.create(household=self.household, user=self.user4, role="manager", status=HouseholdMemberStatus.ACTIVE, joined_at=timezone.now().date())
        with self.assertRaises(ValidationError):
            manager = HouseholdManager(household=self.household, member=m4, started_at=timezone.now().date())
            manager.full_clean()

    def test_household_manager_must_belong_to_household(self):
        other_address = Address.objects.create(line_1="Line 2", city="Dhaka")
        other_plot = Plot.objects.create(name="Plot2", code="P2", address=other_address, area_size=100)
        other_building = Building.objects.create(plot=other_plot, name="Building2", code="B2", total_floors=1)
        other_floor = Floor.objects.create(building=other_building, floor_number=1)
        other_flat = Flat.objects.create(floor=other_floor, flat_number="B1", size_sqft=500)
        other_household = Household.objects.create(flat=other_flat, name="HH2", status="active")
        member = HouseholdMember.objects.create(household=other_household, user=self.user1, role="manager", status=HouseholdMemberStatus.ACTIVE, joined_at=timezone.now().date())
        with self.assertRaises(ValidationError):
            manager = HouseholdManager(household=self.household, member=member, started_at=timezone.now().date())
            manager.full_clean()
