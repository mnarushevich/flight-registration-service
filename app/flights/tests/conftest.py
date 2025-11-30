"""
Pytest fixtures for Flight app tests.

This module provides reusable fixtures following pytest-django best practices:
- Database access configuration
- Common test data setup
- Client fixtures for integration tests
"""

import pytest
from django.test import Client

from flights.models import Flight, Passenger

from .factories import FlightFactory, PassengerFactory

# ============================================================================
# Database Configuration
# ============================================================================


@pytest.fixture
def db_access(db):
    """Marker fixture to enable database access."""
    pass


# ============================================================================
# Model Fixtures
# ============================================================================


@pytest.fixture
def flight(db) -> Flight:
    """Create a single flight instance."""
    return FlightFactory(
        origin="New York",
        destination="London",
        duration=420,
        type="Commercial",
        seats=180,
    )


@pytest.fixture
def flight_data() -> dict:
    """Return valid flight data dictionary for form/view tests."""
    return {
        "origin": "Paris",
        "destination": "Tokyo",
        "duration": 720,
        "type": "Commercial",
        "seats": 250,
    }


@pytest.fixture
def invalid_flight_data() -> dict:
    """Return invalid flight data for testing validation."""
    return {
        "origin": "",  # Required field
        "destination": "London",
        "duration": "not-a-number",  # Should be integer
        "type": "Commercial",
        "seats": -10,  # Negative seats
    }


@pytest.fixture
def multiple_flights(db) -> list[Flight]:
    """Create multiple flight instances for list view testing."""
    return FlightFactory.create_batch(5)


@pytest.fixture
def passenger(db, flight) -> Passenger:
    """Create a passenger with an associated flight."""
    return PassengerFactory(flights=[flight])


@pytest.fixture
def passenger_without_flights(db) -> Passenger:
    """Create a passenger without any flights."""
    return PassengerFactory()


# ============================================================================
# Client Fixtures
# ============================================================================


@pytest.fixture
def client() -> Client:
    """Return a Django test client."""
    return Client()


@pytest.fixture
def authenticated_client(client, django_user_model, db) -> Client:
    """Return an authenticated Django test client."""
    user = django_user_model.objects.create_user(
        username="testuser",
        password="testpass123",
    )
    client.force_login(user)
    return client


# ============================================================================
# URL Fixtures
# ============================================================================


@pytest.fixture
def flight_list_url() -> str:
    """Return the flight list URL."""
    return "/flights/"


@pytest.fixture
def flight_create_url() -> str:
    """Return the flight create URL."""
    return "/flights/create/"


@pytest.fixture
def flight_detail_url(flight) -> str:
    """Return the flight detail URL for the fixture flight."""
    return f"/flights/{flight.pk}/"


@pytest.fixture
def flight_update_url(flight) -> str:
    """Return the flight update URL for the fixture flight."""
    return f"/flights/{flight.pk}/update/"


@pytest.fixture
def flight_delete_url(flight) -> str:
    """Return the flight delete URL for the fixture flight."""
    return f"/flights/{flight.pk}/delete/"
