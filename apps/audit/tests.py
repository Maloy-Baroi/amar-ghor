# house_management/apps/audit/tests.py
from django.test import TestCase

from apps.accounts.models import User
from .models import AuditLog


class AuditTests(TestCase):
    def test_audit_log_append_only(self):
        user = User.objects.create_user(email="audit@example.com", password="password123")
        log = AuditLog.objects.create(actor=user, action="create", entity_type="test", entity_id=1)
        with self.assertRaises(ValueError):
            log.save()
        with self.assertRaises(ValueError):
            log.delete()
