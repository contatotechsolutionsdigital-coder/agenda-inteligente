"""
Tests for the health check endpoint (Phase 1).

Covers:
- Happy path: database available → 200 {"status": "healthy"}
- Failure path: database unavailable → 500 {"status": "unhealthy"}
- Unauthenticated access: must not require credentials
"""

from unittest.mock import MagicMock, patch

import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient


@pytest.fixture
def api_client() -> APIClient:
    return APIClient()


@pytest.mark.django_db
def test_health_check_returns_200_when_db_is_available(api_client: APIClient) -> None:
    """The health endpoint must return 200 and 'healthy' when the DB responds."""
    url = reverse("health-check")
    response = api_client.get(url)

    assert response.status_code == status.HTTP_200_OK
    assert response.data["status"] == "healthy"
    assert response.data["database"] == "connected"


def test_health_check_returns_500_when_db_is_unavailable(api_client: APIClient) -> None:
    """The health endpoint must return 500 and 'unhealthy' when the DB is down."""
    from django.db import OperationalError

    url = reverse("health-check")

    with patch("core.views.connection") as mock_conn:
        mock_conn.cursor.side_effect = OperationalError("Connection refused")
        response = api_client.get(url)

    assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR
    assert response.data["status"] == "unhealthy"
    assert response.data["database"] == "unavailable"
    # Must NOT expose internal error details to the caller
    assert "detail" not in response.data


def test_health_check_does_not_require_authentication(api_client: APIClient) -> None:
    """The health endpoint must be publicly accessible without credentials."""
    url = reverse("health-check")

    mock_cursor = MagicMock()
    mock_cursor.__enter__ = lambda s: s
    mock_cursor.__exit__ = MagicMock(return_value=False)

    with patch("core.views.connection") as mock_conn:
        mock_conn.cursor.return_value = mock_cursor
        response = api_client.get(url)

    assert response.status_code not in (
        status.HTTP_401_UNAUTHORIZED,
        status.HTTP_403_FORBIDDEN,
    )
