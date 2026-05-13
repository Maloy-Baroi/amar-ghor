# house_management/apps/bills/tests.py
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from apps.accounts.models import Address, User
from apps.households.models import Household, HouseholdManager, HouseholdMember
from apps.properties.models import Building, Flat, Floor, Plot
from .models import Bill


class BillTests(TestCase):
    def setUp(self):
        self.manager = User.objects.create_user(email="manager@example.com", password="password123")
        address = Address.objects.create(line_1="Line 1", city="Dhaka")
        plot = Plot.objects.create(name="Plot", code="P1", address=address, area_size=100)
        building = Building.objects.create(plot=plot, name="Building", code="B1", total_floors=1)
        floor = Floor.objects.create(building=building, floor_number=1)
        flat = Flat.objects.create(floor=floor, flat_number="A1", size_sqft=500)
        household = Household.objects.create(flat=flat, name="HH1", status="active")
        member = HouseholdMember.objects.create(household=household, user=self.manager, role="manager", status="active", joined_at=timezone.now().date())
        HouseholdManager.objects.create(household=household, member=member, started_at=timezone.now().date())
        self.household = household

    def test_bill_paid_by_user_must_be_active_manager(self):
        bill = Bill(
            household=self.household,
            bill_type="electricity",
            title="Bill",
            billing_month=1,
            billing_year=2025,
            amount=100,
            due_date=timezone.now().date(),
            paid_by_user=self.manager,
        )
        bill.full_clean()
        bill.save()
        other_user = User.objects.create_user(email="other@example.com", password="password123")
        bill2 = Bill(
            household=self.household,
            bill_type="electricity",
            title="Bill2",
            billing_month=2,
            billing_year=2025,
            amount=100,
            due_date=timezone.now().date(),
            paid_by_user=other_user,
        )
        with self.assertRaises(ValidationError):
            bill2.full_clean()
