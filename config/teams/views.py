from drf_spectacular.utils import extend_schema
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from .serializers import TeamSerializer, TeamCreateSerializer
from .models import Team
from .permissions import IsTeamOwner


class TeamViewSet(ModelViewSet):
    serializer_class = TeamSerializer
    permission_classes = [IsAuthenticated, IsTeamOwner]

    def get_queryset(self):
        # Only teams where the user is a member
        return Team.objects.filter(members=self.request.user)

    def perform_create(self, serializer):
        # Set owner securely from logged-in user
        team = serializer.save(owner=self.request.user)
        team.members.add(self.request.user)

    @extend_schema(
        summary="Create a new team",
        request=TeamCreateSerializer,
        responses={201: TeamSerializer},
        tags=["Teams"],
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @extend_schema(
        summary="List my teams",
        responses={200: TeamSerializer(many=True)},
        tags=["Teams"],
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
