# house_management/apps/ownership/tests.py
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from apps.accounts.models import User
from .models import Ownership
from .choices import OwnershipScopeType, OwnershipStatus


class OwnershipTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="owner@example.com", password="password123")

    def test_ownership_share_cannot_exceed_100(self):
        Ownership.objects.create(
            owner=self.user,
            scope_type=OwnershipScopeType.FLAT,
            scope_id=1,
            share_percentage=Decimal("60.00"),
            status=OwnershipStatus.ACTIVE,
            started_at=timezone.now().date(),
        )
        with self.assertRaises(ValidationError):
            record = Ownership(
                owner=self.user,
                scope_type=OwnershipScopeType.FLAT,
                scope_id=1,
                share_percentage=Decimal("50.00"),
                status=OwnershipStatus.ACTIVE,
                started_at=timezone.now().date(),
            )
            record.full_clean()
