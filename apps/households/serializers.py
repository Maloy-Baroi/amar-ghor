# house_management/apps/households/serializers.py
from rest_framework import serializers

from .models import Household, HouseholdManager, HouseholdMember


class HouseholdSerializer(serializers.ModelSerializer):
    class Meta:
        model = Household
        fields = "__all__"


class HouseholdMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = HouseholdMember
        fields = "__all__"


class HouseholdManagerSerializer(serializers.ModelSerializer):
    class Meta:
        model = HouseholdManager
        fields = "__all__"
