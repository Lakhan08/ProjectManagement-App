from drf_spectacular.utils import extend_schema
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from .serializers import RegisterSerializer

@extend_schema(
    summary="Register a new user",
    request=RegisterSerializer,
    responses={201: RegisterSerializer},
    tags=["Authentication"],
)
class RegisterView(CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]
