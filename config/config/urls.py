from django.contrib import admin
from django.urls import path, include

from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)

from teams.views import TeamViewSet
from boards.views import BoardViewSet
from accounts.views import RegisterView


# -------------------------
# DRF Router
# -------------------------
router = DefaultRouter()
router.register("teams", TeamViewSet, basename="teams")
router.register("boards", BoardViewSet, basename="boards")


# -------------------------
# URL Patterns
# -------------------------
urlpatterns = [
    # Admin
    path("admin/", admin.site.urls),

    # Auth
    path("api/register/", RegisterView.as_view(), name="register"),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # API routes
    path("api/", include(router.urls)),

    # Swagger / OpenAPI
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
]
