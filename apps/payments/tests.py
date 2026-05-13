# house_management/apps/payments/tests.py
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from apps.accounts.models import User
from .models import Due, Payment, PaymentAllocation


class PaymentTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="pay@example.com", password="password123")

    def test_payment_allocation_cannot_exceed_due(self):
        due = Due.objects.create(
            user=self.user,
            reference_type="rent",
            reference_id=1,
            amount=100,
            paid_amount=0,
            due_date=timezone.now().date(),
        )
        payment = Payment.objects.create(
            payer=self.user,
            reference_type="rent",
            reference_id=1,
            amount=80,
            method="cash",
            status="completed",
        )
        allocation = PaymentAllocation(payment=payment, due=due, amount=120)
        with self.assertRaises(ValidationError):
            allocation.full_clean()
