# Test configuration and fixtures for the FastAPI application

import pytest
from fastapi.testclient import TestClient
from service.main import APP


@pytest.fixture(scope="class")
def client():
    """Create a test client for the FastAPI app."""
    instance = TestClient(APP)
    return instance
