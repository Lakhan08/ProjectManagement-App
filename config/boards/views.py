from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from drf_spectacular.utils import extend_schema

from .models import Board
from .serializers import BoardSerializer, TaskSerializer, TaskCreateSerializer
from .permissions import IsBoardTeamMember


class BoardViewSet(ModelViewSet):
    serializer_class = BoardSerializer
    permission_classes = [IsAuthenticated, IsBoardTeamMember]

    def get_queryset(self):
        return Board.objects.select_related("team").filter(
            team__members=self.request.user
        )

    def perform_create(self, serializer):
        team = serializer.validated_data["team"]

        if not team.members.filter(id=self.request.user.id).exists():
            raise PermissionDenied("You are not a member of this team")

        serializer.save()

    @extend_schema(
        summary="Create a task in a board",
        request=TaskCreateSerializer,
        responses={201: TaskSerializer},
        tags=["Tasks"],
    )
    @action(detail=True, methods=["post"], url_path="tasks")
    def create_task(self, request, pk=None):
        board = self.get_object()

        serializer = TaskCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = serializer.save(board=board)

        return Response(TaskSerializer(task).data, status=201)

    @extend_schema(
        summary="List tasks in a board",
        responses={200: TaskSerializer(many=True)},
        tags=["Tasks"],
    )
    @action(detail=True, methods=["get"], url_path="tasks")
    def list_tasks(self, request, pk=None):
        serializer = TaskSerializer(self.get_object().tasks.all(), many=True)
        return Response(serializer.data)
