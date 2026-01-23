"""Pytest fixtures for icalcreate tests."""

import os
import tempfile
from datetime import datetime, timedelta
import pytest
import pytz


@pytest.fixture
def sample_datetime_utc():
    """Return a sample UTC datetime for testing."""
    return pytz.UTC.localize(datetime(2024, 12, 25, 14, 0, 0))


@pytest.fixture
def sample_datetime_ny():
    """Return a sample New York timezone datetime for testing."""
    tz = pytz.timezone("America/New_York")
    return tz.localize(datetime(2024, 12, 25, 14, 0, 0))


@pytest.fixture
def sample_duration_1h():
    """Return a 1-hour timedelta."""
    return timedelta(hours=1)


@pytest.fixture
def sample_duration_30m():
    """Return a 30-minute timedelta."""
    return timedelta(minutes=30)


@pytest.fixture
def sample_duration_1h30m():
    """Return a 1.5-hour timedelta."""
    return timedelta(hours=1, minutes=30)


@pytest.fixture
def temp_output_dir():
    """Create a temporary directory for output files."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


@pytest.fixture
def temp_ics_file(temp_output_dir):
    """Return a path to a temporary .ics file."""
    return os.path.join(temp_output_dir, "test_event.ics")
