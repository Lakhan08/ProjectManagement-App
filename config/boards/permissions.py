from rest_framework.permissions import BasePermission

class IsBoardTeamMember(BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user in obj.team.members.all()
