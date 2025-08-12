## API tests

import pytest
from fastapi.testclient import TestClient
from http import HTTPStatus


class TestAPIHealth:
    """Test cases for API health and basic functionality."""

    def test_api_is_accessible(self, client):
        """Test that the API is accessible and returns appropriate error for GET."""
        # The endpoint only accepts POST, so GET should return Method Not Allowed
        response = client.get("/c/state-of-work")
        assert response.status_code == 405  # Method Not Allowed

    def test_non_existent_endpoint(self, client):
        """Test accessing non-existent endpoint."""
        response = client.get("/non-existent-endpoint")
        assert response.status_code == HTTPStatus.NOT_FOUND  # Not Found

    def test_options_request(self, client):
        """Test OPTIONS request to the endpoint."""
        response = client.options("/reports/state-of-work")
        # Should either be 405 (Method Not Allowed) or 200 with allowed methods
        assert response.status_code in [HTTPStatus.OK, HTTPStatus.METHOD_NOT_ALLOWED]
