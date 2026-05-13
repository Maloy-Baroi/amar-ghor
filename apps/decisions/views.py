# house_management/apps/decisions/views.py
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.households.models import HouseholdManager
from .models import ManagerDecision, ManagerVote
from .serializers import ManagerDecisionSerializer, ManagerVoteSerializer
from .services import DecisionService


class ManagerDecisionViewSet(viewsets.ModelViewSet):
    queryset = ManagerDecision.objects.select_related("household", "created_by", "owner_override_by")
    serializer_class = ManagerDecisionSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("title", "household__name", "created_by__email")
    ordering_fields = ("opened_at", "closed_at")
    filterset_fields = ("status", "decision_type", "household")

    @action(detail=True, methods=["post"])
    def evaluate(self, request, pk=None):
        decision = self.get_object()
        decision = DecisionService.evaluate(decision)
        return Response(self.get_serializer(decision).data)

    @action(detail=True, methods=["post"])
    def resolve_by_toss(self, request, pk=None):
        decision = self.get_object()
        decision = DecisionService.resolve_by_toss(decision)
        return Response(self.get_serializer(decision).data)

    @action(detail=True, methods=["post"])
    def owner_override(self, request, pk=None):
        decision = self.get_object()
        reason = request.data.get("reason", "")
        decision = DecisionService.owner_override(decision, request.user, reason)
        return Response(self.get_serializer(decision).data)


class ManagerVoteViewSet(viewsets.ModelViewSet):
    queryset = ManagerVote.objects.select_related("decision", "manager", "manager__member")
    serializer_class = ManagerVoteSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ("decision__title", "manager__member__user__email")
    ordering_fields = ("voted_at",)
    filterset_fields = ("decision", "choice")

    @action(detail=False, methods=["post"])
    def cast_vote(self, request):
        decision_id = request.data.get("decision")
        manager_id = request.data.get("manager")
        choice = request.data.get("choice")
        reason = request.data.get("reason", "")
        decision = ManagerDecision.objects.get(pk=decision_id)
        manager = HouseholdManager.objects.get(pk=manager_id)
        vote = DecisionService.cast_vote(decision, manager, choice, reason)
        return Response(ManagerVoteSerializer(vote).data, status=status.HTTP_201_CREATED)
