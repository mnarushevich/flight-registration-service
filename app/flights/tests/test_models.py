"""
Unit tests for Flight app models.

These tests verify:
- Model field constraints and validation
- String representations
- Model relationships
- Model methods and properties
"""

import pytest

from flights.models import Flight, Passenger

from .factories import FlightFactory, PassengerFactory

# ============================================================================
# Flight Model Tests
# ============================================================================


@pytest.mark.unit
class TestFlightModel:
    """Test cases for the Flight model."""

    def test_create_flight(self, db):
        """Test that a flight can be created with valid data."""
        flight = FlightFactory(
            origin="New York",
            destination="London",
            duration=420,
            type="Commercial",
            seats=180,
        )

        assert flight.pk is not None
        assert flight.origin == "New York"
        assert flight.destination == "London"
        assert flight.duration == 420
        assert flight.type == "Commercial"
        assert flight.seats == 180

    def test_flight_str_representation(self, flight):
        """Test the string representation of a flight."""
        expected = f"{flight.id}: {flight.origin} to {flight.destination}"
        assert str(flight) == expected

    def test_flight_origin_max_length(self, db):
        """Test that origin field respects max_length constraint."""
        max_length = Flight._meta.get_field("origin").max_length
        assert max_length == 64

    def test_flight_destination_max_length(self, db):
        """Test that destination field respects max_length constraint."""
        max_length = Flight._meta.get_field("destination").max_length
        assert max_length == 64

    def test_flight_type_max_length(self, db):
        """Test that type field respects max_length constraint."""
        max_length = Flight._meta.get_field("type").max_length
        assert max_length == 64

    def test_flight_duration_is_integer(self, flight):
        """Test that duration is stored as an integer."""
        assert isinstance(flight.duration, int)

    def test_flight_seats_is_integer(self, flight):
        """Test that seats is stored as an integer."""
        assert isinstance(flight.seats, int)

    def test_flight_passengers_relationship(self, db):
        """Test the many-to-many relationship between flights and passengers."""
        flight = FlightFactory()
        passenger1 = PassengerFactory(flights=[flight])
        passenger2 = PassengerFactory(flights=[flight])

        assert flight.passengers.count() == 2
        assert passenger1 in flight.passengers.all()
        assert passenger2 in flight.passengers.all()

    def test_flight_can_have_no_passengers(self, flight):
        """Test that a flight can exist without passengers."""
        assert flight.passengers.count() == 0

    def test_multiple_flights_creation(self, multiple_flights):
        """Test creating multiple flights."""
        assert len(multiple_flights) == 5
        assert Flight.objects.count() == 5


# ============================================================================
# Passenger Model Tests
# ============================================================================


@pytest.mark.unit
class TestPassengerModel:
    """Test cases for the Passenger model."""

    def test_create_passenger(self, db):
        """Test that a passenger can be created with valid data."""
        passenger = PassengerFactory(
            first_name="John",
            last_name="Doe",
            nationality="American",
        )

        assert passenger.pk is not None
        assert passenger.first_name == "John"
        assert passenger.last_name == "Doe"
        assert passenger.nationality == "American"

    def test_passenger_str_representation(self, db):
        """Test the string representation of a passenger."""
        passenger = PassengerFactory(
            first_name="Jane",
            last_name="Smith",
        )
        assert str(passenger) == "Jane Smith"

    def test_passenger_first_name_max_length(self, db):
        """Test that first_name field respects max_length constraint."""
        max_length = Passenger._meta.get_field("first_name").max_length
        assert max_length == 64

    def test_passenger_last_name_max_length(self, db):
        """Test that last_name field respects max_length constraint."""
        max_length = Passenger._meta.get_field("last_name").max_length
        assert max_length == 64

    def test_passenger_nationality_max_length(self, db):
        """Test that nationality field respects max_length constraint."""
        max_length = Passenger._meta.get_field("nationality").max_length
        assert max_length == 64

    def test_passenger_can_have_multiple_flights(self, db):
        """Test that a passenger can be on multiple flights."""
        flight1 = FlightFactory()
        flight2 = FlightFactory()
        flight3 = FlightFactory()

        passenger = PassengerFactory(flights=[flight1, flight2, flight3])

        assert passenger.flights.count() == 3

    def test_passenger_flights_blank_allowed(self, passenger_without_flights):
        """Test that a passenger can exist without any flights (blank=True)."""
        assert passenger_without_flights.flights.count() == 0

    def test_passenger_flight_relationship_bidirectional(self, passenger):
        """Test that the flight-passenger relationship works both ways."""
        flight = passenger.flights.first()
        assert passenger in flight.passengers.all()


# ============================================================================
# Model Relationship Tests
# ============================================================================


@pytest.mark.unit
class TestFlightPassengerRelationship:
    """Test the many-to-many relationship between Flight and Passenger."""

    def test_add_passenger_to_flight(self, db):
        """Test adding a passenger to a flight."""
        flight = FlightFactory()
        passenger = PassengerFactory()

        passenger.flights.add(flight)

        assert flight in passenger.flights.all()
        assert passenger in flight.passengers.all()

    def test_remove_passenger_from_flight(self, db):
        """Test removing a passenger from a flight."""
        flight = FlightFactory()
        passenger = PassengerFactory(flights=[flight])

        passenger.flights.remove(flight)

        assert flight not in passenger.flights.all()
        assert passenger not in flight.passengers.all()

    def test_delete_flight_does_not_delete_passenger(self, db):
        """Test that deleting a flight doesn't delete associated passengers."""
        flight = FlightFactory()
        passenger = PassengerFactory(flights=[flight])
        passenger_pk = passenger.pk

        flight.delete()

        # Passenger should still exist
        assert Passenger.objects.filter(pk=passenger_pk).exists()

    def test_delete_passenger_does_not_delete_flight(self, db):
        """Test that deleting a passenger doesn't delete associated flights."""
        flight = FlightFactory()
        passenger = PassengerFactory(flights=[flight])
        flight_pk = flight.pk

        passenger.delete()

        # Flight should still exist
        assert Flight.objects.filter(pk=flight_pk).exists()

    def test_related_name_passengers(self, db):
        """Test that the related_name 'passengers' works correctly."""
        flight = FlightFactory()
        passengers = PassengerFactory.create_batch(3, flights=[flight])

        # Access passengers through the related_name
        flight_passengers = flight.passengers.all()

        assert flight_passengers.count() == 3
        for passenger in passengers:
            assert passenger in flight_passengers
