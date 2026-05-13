# house_management/apps/food/tests.py
from datetime import timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from apps.accounts.models import Address, User
from apps.households.models import Household, HouseholdMember
from apps.properties.models import Building, Flat, Floor, Plot
from .models import MealOptIn, MealSchedule


class FoodTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="food@example.com", password="password123")
        address = Address.objects.create(line_1="Line 1", city="Dhaka")
        plot = Plot.objects.create(name="Plot", code="P1", address=address, area_size=100)
        building = Building.objects.create(plot=plot, name="Building", code="B1", total_floors=1)
        floor = Floor.objects.create(building=building, floor_number=1)
        flat = Flat.objects.create(floor=floor, flat_number="A1", size_sqft=500)
        household = Household.objects.create(flat=flat, name="HH1", status="active")
        self.household = household
        self.member = HouseholdMember.objects.create(household=household, user=self.user, role="member", status="active", joined_at=timezone.now().date())

    def test_meal_opt_in_cutoff(self):
        self.household.meal_cutoff_hour = 0
        self.household.save(update_fields=["meal_cutoff_hour", "updated_at"])
        schedule = MealSchedule.objects.create(household=self.household, meal_date=timezone.now().date(), meal_type="lunch", menu="Rice")
        opt = MealOptIn(schedule=schedule, member=self.member, status="opted_in", quantity=1)
        with self.assertRaises(ValidationError):
            opt.full_clean()

    def test_menu_change_cutoff(self):
        self.household.menu_change_cutoff_hour = 0
        self.household.save(update_fields=["menu_change_cutoff_hour", "updated_at"])
        schedule = MealSchedule.objects.create(household=self.household, meal_date=timezone.now().date(), meal_type="dinner", menu="Rice")
        schedule.menu = "New menu"
        with self.assertRaises(ValidationError):
            schedule.full_clean()
