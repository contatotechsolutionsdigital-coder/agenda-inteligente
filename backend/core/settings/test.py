"""
Test settings — uses a separate database to isolate test runs.
Loaded automatically when DJANGO_SETTINGS_MODULE=core.settings.test.
"""

from .base import *  # noqa: F401, F403

# Use SQLite in-memory for fast, isolated tests
# The health check DB test will mock the connection
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    }
}

# Silence logs during tests
LOGGING = {
    "version": 1,
    "disable_existing_loggers": True,
    "handlers": {},
    "root": {"handlers": []},
}

SECRET_KEY = "test-secret-key-not-for-production-use"  # noqa: S105
DEBUG = True
ALLOWED_HOSTS = ["*"]
