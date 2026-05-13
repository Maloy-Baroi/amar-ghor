# house_management/apps/tenancy/tests.py
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from apps.accounts.models import Address, User
from apps.properties.models import Building, Flat, Floor, Plot
from .choices import RentalAgreementStatus
from .models import RentalAgreement


class TenancyTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="tenant@example.com", password="password123")
        address = Address.objects.create(line_1="Line 1", city="Dhaka")
        plot = Plot.objects.create(name="Plot", code="P1", address=address, area_size=100)
        building = Building.objects.create(plot=plot, name="Building", code="B1", total_floors=1)
        floor = Floor.objects.create(building=building, floor_number=1)
        self.flat = Flat.objects.create(floor=floor, flat_number="A1", size_sqft=500)

    def test_one_active_rental_agreement_per_flat(self):
        RentalAgreement.objects.create(
            flat=self.flat,
            primary_tenant=self.user,
            agreement_number="AG-1",
            status=RentalAgreementStatus.ACTIVE,
            start_date=timezone.now().date(),
            monthly_rent=1000,
        )
        with self.assertRaises(ValidationError):
            agreement = RentalAgreement(
                flat=self.flat,
                primary_tenant=self.user,
                agreement_number="AG-2",
                status=RentalAgreementStatus.ACTIVE,
                start_date=timezone.now().date(),
                monthly_rent=1000,
            )
            agreement.full_clean()
