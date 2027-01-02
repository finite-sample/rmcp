"""Verify that the configuration API exposes resolvable type annotations."""

from typing import get_type_hints

from rmcp.config.models import LoggingConfig
from rmcp.types import LogLevel


def test_logging_level_type():
    """Preserve the declared log level when inspecting the configuration."""
    assert get_type_hints(LoggingConfig)["level"] == LogLevel
