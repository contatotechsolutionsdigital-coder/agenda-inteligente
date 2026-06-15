"""
Root URL configuration — Phase 1 scope only.
No authentication, business, or domain routes here.
"""

from django.urls import path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

from core.views import health_check

urlpatterns = [
    # ── Health ──────────────────────────────────────────────────────────────
    path("health/", health_check, name="health-check"),
    # ── OpenAPI schema ──────────────────────────────────────────────────────
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
]
