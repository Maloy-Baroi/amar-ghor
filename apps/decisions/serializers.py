# house_management/apps/decisions/serializers.py
from rest_framework import serializers

from .models import ManagerDecision, ManagerVote


class ManagerDecisionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManagerDecision
        fields = "__all__"


class ManagerVoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManagerVote
        fields = "__all__"
