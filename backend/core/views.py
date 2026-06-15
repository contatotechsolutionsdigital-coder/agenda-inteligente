"""
Health check view for the Agenda Inteligente backend.

Returns:
    200 OK  {"status": "healthy", "database": "connected"}
    500     {"status": "unhealthy", "database": "unavailable", "detail": "<message>"}

This endpoint does NOT require authentication.
It is the ONLY view in this Phase 1 scope.
"""

import logging

from django.db import connection, OperationalError
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response

logger = logging.getLogger("agenda")


@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request: Request) -> Response:
    """Verify that the application and its database connection are operational."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
    except OperationalError as exc:
        logger.error("Health check failed: database unavailable — %s", exc)
        return Response(
            {"status": "unhealthy", "database": "unavailable"},
            status=500,
        )

    return Response({"status": "healthy", "database": "connected"})
