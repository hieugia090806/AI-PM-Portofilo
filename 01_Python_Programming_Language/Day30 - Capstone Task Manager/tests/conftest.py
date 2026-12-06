"""Shared fixtures for every test file in this folder (given)."""
from datetime import date

import pytest

from taskman.service import TaskService
from taskman.storage import TaskRepository

TODAY = date(2026, 12, 6)


@pytest.fixture
def repo():
    return TaskRepository(":memory:")


@pytest.fixture
def service(repo):
    return TaskService(repo, today=lambda: TODAY)
