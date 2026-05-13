# house_management/apps/permissions/tests.py
from django.core.exceptions import ValidationError
from django.test import TestCase

from apps.accounts.models import User
from .choices import ScopeType
from .models import Role, RoleAssignment


class RoleAssignmentTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="role@example.com", password="password123")
        self.role = Role.objects.create(name="Owner", code="owner")

    def test_role_assignment_scope_validation(self):
        assignment = RoleAssignment(user=self.user, role=self.role, scope_type=ScopeType.GLOBAL, scope_id=1)
        with self.assertRaises(ValidationError):
            assignment.full_clean()
        assignment = RoleAssignment(user=self.user, role=self.role, scope_type=ScopeType.FLAT, scope_id=None)
        with self.assertRaises(ValidationError):
            assignment.full_clean()
