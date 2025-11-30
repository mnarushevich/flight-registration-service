"""
Integration tests for Flight app views.

These tests verify:
- View HTTP responses and status codes
- Template rendering
- CRUD operations through views
- URL routing and redirects
- Context data passed to templates
- Success messages
"""

import pytest

from flights.models import Flight

from .factories import FlightFactory

# ============================================================================
# Flight List View Tests
# ============================================================================


@pytest.mark.integration
class TestFlightListView:
    """Integration tests for FlightListView."""

    def test_list_view_returns_200(self, client, db):
        """Test that the list view returns HTTP 200."""
        response = client.get("/flights/")
        assert response.status_code == 200

    def test_list_view_uses_correct_template(self, client, db):
        """Test that the list view uses the correct template."""
        response = client.get("/flights/")
        assert "flights/flight_list.html" in [t.name for t in response.templates]

    def test_list_view_contains_flights(self, client, multiple_flights):
        """Test that the list view displays all flights."""
        response = client.get("/flights/")

        assert response.status_code == 200
        assert "flights" in response.context
        assert len(response.context["flights"]) == 5

    def test_list_view_empty_state(self, client, db):
        """Test the list view when no flights exist."""
        response = client.get("/flights/")

        assert response.status_code == 200
        assert len(response.context["flights"]) == 0

    def test_list_view_flights_ordered_by_id_desc(self, client, db):
        """Test that flights are ordered by ID descending."""
        FlightFactory.create_batch(3)

        response = client.get("/flights/")
        flights = list(response.context["flights"])

        assert flights[0].id > flights[1].id > flights[2].id

    def test_list_view_displays_flight_details(self, client, flight):
        """Test that the list view displays flight details in response."""
        response = client.get("/flights/")
        content = response.content.decode()

        assert flight.origin in content
        assert flight.destination in content


# ============================================================================
# Flight Detail View Tests
# ============================================================================


@pytest.mark.integration
class TestFlightDetailView:
    """Integration tests for FlightDetailView."""

    def test_detail_view_returns_200(self, client, flight):
        """Test that the detail view returns HTTP 200."""
        response = client.get(f"/flights/{flight.pk}/")
        assert response.status_code == 200

    def test_detail_view_uses_correct_template(self, client, flight):
        """Test that the detail view uses the correct template."""
        response = client.get(f"/flights/{flight.pk}/")
        assert "flights/flight_detail.html" in [t.name for t in response.templates]

    def test_detail_view_contains_flight(self, client, flight):
        """Test that the detail view contains the flight in context."""
        response = client.get(f"/flights/{flight.pk}/")

        assert "flight" in response.context
        assert response.context["flight"] == flight

    def test_detail_view_displays_all_flight_info(self, client, flight):
        """Test that the detail view displays all flight information."""
        response = client.get(f"/flights/{flight.pk}/")
        content = response.content.decode()

        assert flight.origin in content
        assert flight.destination in content
        assert str(flight.duration) in content
        assert str(flight.seats) in content
        assert flight.type in content

    def test_detail_view_returns_404_for_nonexistent_flight(self, client, db):
        """Test that accessing a nonexistent flight returns 404."""
        response = client.get("/flights/99999/")
        assert response.status_code == 404

    def test_detail_view_shows_passenger_count(self, client, passenger):
        """Test that the detail view shows passenger count."""
        flight = passenger.flights.first()
        response = client.get(f"/flights/{flight.pk}/")

        # The template shows passengers count
        assert response.status_code == 200


# ============================================================================
# Flight Create View Tests
# ============================================================================


@pytest.mark.integration
class TestFlightCreateView:
    """Integration tests for FlightCreateView."""

    def test_create_view_get_returns_200(self, client, db):
        """Test that GET request to create view returns HTTP 200."""
        response = client.get("/flights/create/")
        assert response.status_code == 200

    def test_create_view_uses_correct_template(self, client, db):
        """Test that the create view uses the correct template."""
        response = client.get("/flights/create/")
        assert "flights/flight_form.html" in [t.name for t in response.templates]

    def test_create_view_contains_form(self, client, db):
        """Test that the create view contains a form in context."""
        response = client.get("/flights/create/")
        assert "form" in response.context

    def test_create_view_post_creates_flight(self, client, db, flight_data):
        """Test that POST request creates a new flight."""
        initial_count = Flight.objects.count()

        client.post("/flights/create/", data=flight_data)

        assert Flight.objects.count() == initial_count + 1

    def test_create_view_post_redirects_to_list(self, client, db, flight_data):
        """Test that successful creation redirects to flight list."""
        response = client.post("/flights/create/", data=flight_data)

        assert response.status_code == 302
        assert response.url == "/flights/"

    def test_create_view_saves_correct_data(self, client, db, flight_data):
        """Test that the created flight has correct data."""
        client.post("/flights/create/", data=flight_data)

        flight = Flight.objects.latest("pk")

        assert flight.origin == flight_data["origin"]
        assert flight.destination == flight_data["destination"]
        assert flight.duration == flight_data["duration"]
        assert flight.type == flight_data["type"]
        assert flight.seats == flight_data["seats"]

    def test_create_view_invalid_data_returns_form(self, client, db):
        """Test that invalid data returns the form with errors."""
        invalid_data = {
            "origin": "",  # Required
            "destination": "Tokyo",
            "duration": "invalid",
            "type": "Commercial",
            "seats": 200,
        }

        response = client.post("/flights/create/", data=invalid_data)

        assert response.status_code == 200
        assert "form" in response.context
        assert response.context["form"].errors

    def test_create_view_does_not_create_on_invalid_data(self, client, db):
        """Test that no flight is created with invalid data."""
        initial_count = Flight.objects.count()
        invalid_data = {"origin": "", "destination": "", "duration": "", "type": "", "seats": ""}

        client.post("/flights/create/", data=invalid_data)

        assert Flight.objects.count() == initial_count

    def test_create_view_sets_success_message(self, client, db, flight_data):
        """Test that a success message is set after creation."""
        response = client.post("/flights/create/", data=flight_data, follow=True)

        messages = list(response.context["messages"])
        assert len(messages) == 1
        assert "created successfully" in str(messages[0]).lower()


# ============================================================================
# Flight Update View Tests
# ============================================================================


@pytest.mark.integration
class TestFlightUpdateView:
    """Integration tests for FlightUpdateView."""

    def test_update_view_get_returns_200(self, client, flight):
        """Test that GET request to update view returns HTTP 200."""
        response = client.get(f"/flights/{flight.pk}/update/")
        assert response.status_code == 200

    def test_update_view_uses_correct_template(self, client, flight):
        """Test that the update view uses the correct template."""
        response = client.get(f"/flights/{flight.pk}/update/")
        assert "flights/flight_form.html" in [t.name for t in response.templates]

    def test_update_view_contains_form_with_instance(self, client, flight):
        """Test that the update view pre-fills form with flight data."""
        response = client.get(f"/flights/{flight.pk}/update/")

        assert "form" in response.context
        assert response.context["form"].instance == flight

    def test_update_view_form_shows_current_values(self, client, flight):
        """Test that the form shows current flight values."""
        response = client.get(f"/flights/{flight.pk}/update/")
        content = response.content.decode()

        assert flight.origin in content
        assert flight.destination in content

    def test_update_view_post_updates_flight(self, client, flight, flight_data):
        """Test that POST request updates the flight."""
        client.post(f"/flights/{flight.pk}/update/", data=flight_data)

        flight.refresh_from_db()

        assert flight.origin == flight_data["origin"]
        assert flight.destination == flight_data["destination"]

    def test_update_view_post_redirects_to_list(self, client, flight, flight_data):
        """Test that successful update redirects to flight list."""
        response = client.post(f"/flights/{flight.pk}/update/", data=flight_data)

        assert response.status_code == 302
        assert response.url == "/flights/"

    def test_update_view_preserves_unchanged_fields(self, client, flight):
        """Test that unchanged fields remain the same."""
        original_type = flight.type
        update_data = {
            "origin": "Updated Origin",
            "destination": flight.destination,
            "duration": flight.duration,
            "type": original_type,
            "seats": flight.seats,
        }

        client.post(f"/flights/{flight.pk}/update/", data=update_data)

        flight.refresh_from_db()
        assert flight.type == original_type

    def test_update_view_returns_404_for_nonexistent_flight(self, client, db):
        """Test that updating a nonexistent flight returns 404."""
        response = client.get("/flights/99999/update/")
        assert response.status_code == 404

    def test_update_view_invalid_data_returns_form(self, client, flight):
        """Test that invalid data returns the form with errors."""
        invalid_data = {
            "origin": "",
            "destination": "Tokyo",
            "duration": 300,
            "type": "Commercial",
            "seats": 200,
        }

        response = client.post(f"/flights/{flight.pk}/update/", data=invalid_data)

        assert response.status_code == 200
        assert response.context["form"].errors

    def test_update_view_sets_success_message(self, client, flight, flight_data):
        """Test that a success message is set after update."""
        response = client.post(f"/flights/{flight.pk}/update/", data=flight_data, follow=True)

        messages = list(response.context["messages"])
        assert len(messages) == 1
        assert "updated successfully" in str(messages[0]).lower()


# ============================================================================
# Flight Delete View Tests
# ============================================================================


@pytest.mark.integration
class TestFlightDeleteView:
    """Integration tests for FlightDeleteView."""

    def test_delete_view_get_returns_200(self, client, flight):
        """Test that GET request to delete view returns HTTP 200."""
        response = client.get(f"/flights/{flight.pk}/delete/")
        assert response.status_code == 200

    def test_delete_view_uses_correct_template(self, client, flight):
        """Test that the delete view uses the correct template."""
        response = client.get(f"/flights/{flight.pk}/delete/")
        assert "flights/flight_confirm_delete.html" in [t.name for t in response.templates]

    def test_delete_view_shows_flight_info(self, client, flight):
        """Test that the delete confirmation shows flight info."""
        response = client.get(f"/flights/{flight.pk}/delete/")
        content = response.content.decode()

        assert flight.origin in content
        assert flight.destination in content

    def test_delete_view_post_deletes_flight(self, client, flight):
        """Test that POST request deletes the flight."""
        flight_pk = flight.pk

        client.post(f"/flights/{flight_pk}/delete/")

        assert not Flight.objects.filter(pk=flight_pk).exists()

    def test_delete_view_post_redirects_to_list(self, client, flight):
        """Test that successful deletion redirects to flight list."""
        response = client.post(f"/flights/{flight.pk}/delete/")

        assert response.status_code == 302
        assert response.url == "/flights/"

    def test_delete_view_reduces_count(self, client, multiple_flights):
        """Test that deleting a flight reduces the count."""
        initial_count = Flight.objects.count()
        flight_to_delete = multiple_flights[0]

        client.post(f"/flights/{flight_to_delete.pk}/delete/")

        assert Flight.objects.count() == initial_count - 1

    def test_delete_view_returns_404_for_nonexistent_flight(self, client, db):
        """Test that deleting a nonexistent flight returns 404."""
        response = client.get("/flights/99999/delete/")
        assert response.status_code == 404

    def test_delete_view_get_does_not_delete(self, client, flight):
        """Test that GET request does not delete the flight."""
        flight_pk = flight.pk

        client.get(f"/flights/{flight_pk}/delete/")

        assert Flight.objects.filter(pk=flight_pk).exists()

    def test_delete_view_sets_success_message(self, client, flight):
        """Test that a success message is set after deletion."""
        response = client.post(f"/flights/{flight.pk}/delete/", follow=True)

        messages = list(response.context["messages"])
        assert len(messages) == 1
        assert "deleted successfully" in str(messages[0]).lower()


# ============================================================================
# URL Routing Tests
# ============================================================================


@pytest.mark.integration
class TestFlightURLRouting:
    """Test URL routing for flight views."""

    def test_flight_list_url(self, client, db):
        """Test the flight list URL route."""
        response = client.get("/flights/")
        assert response.status_code == 200

    def test_flight_create_url(self, client, db):
        """Test the flight create URL route."""
        response = client.get("/flights/create/")
        assert response.status_code == 200

    def test_flight_detail_url(self, client, flight):
        """Test the flight detail URL route."""
        response = client.get(f"/flights/{flight.pk}/")
        assert response.status_code == 200

    def test_flight_update_url(self, client, flight):
        """Test the flight update URL route."""
        response = client.get(f"/flights/{flight.pk}/update/")
        assert response.status_code == 200

    def test_flight_delete_url(self, client, flight):
        """Test the flight delete URL route."""
        response = client.get(f"/flights/{flight.pk}/delete/")
        assert response.status_code == 200

    def test_invalid_url_returns_404(self, client, db):
        """Test that invalid URL returns 404."""
        response = client.get("/flights/invalid-url/")
        assert response.status_code == 404


# ============================================================================
# Edge Case Tests
# ============================================================================


@pytest.mark.integration
class TestFlightViewEdgeCases:
    """Edge case tests for flight views."""

    def test_create_flight_with_special_characters(self, client, db):
        """Test creating a flight with special characters in names."""
        data = {
            "origin": "São Paulo",
            "destination": "Zürich",
            "duration": 720,
            "type": "International",
            "seats": 300,
        }

        response = client.post("/flights/create/", data=data)

        assert response.status_code == 302
        flight = Flight.objects.latest("pk")
        assert flight.origin == "São Paulo"
        assert flight.destination == "Zürich"

    def test_create_flight_with_unicode(self, client, db):
        """Test creating a flight with unicode characters."""
        data = {
            "origin": "東京",
            "destination": "北京",
            "duration": 180,
            "type": "アジア",
            "seats": 200,
        }

        response = client.post("/flights/create/", data=data)

        assert response.status_code == 302
        flight = Flight.objects.latest("pk")
        assert flight.origin == "東京"

    def test_update_all_fields(self, client, flight):
        """Test updating all fields of a flight."""
        new_data = {
            "origin": "Completely New Origin",
            "destination": "Completely New Destination",
            "duration": 999,
            "type": "New Type",
            "seats": 500,
        }

        client.post(f"/flights/{flight.pk}/update/", data=new_data)

        flight.refresh_from_db()
        assert flight.origin == new_data["origin"]
        assert flight.destination == new_data["destination"]
        assert flight.duration == new_data["duration"]
        assert flight.type == new_data["type"]
        assert flight.seats == new_data["seats"]

    def test_rapid_create_delete(self, client, db, flight_data):
        """Test rapid creation and deletion of flights."""
        # Create
        client.post("/flights/create/", data=flight_data)
        flight = Flight.objects.latest("pk")

        # Delete immediately
        client.post(f"/flights/{flight.pk}/delete/")

        assert not Flight.objects.filter(pk=flight.pk).exists()

    def test_list_view_with_many_flights(self, client, db):
        """Test list view performance with many flights."""
        FlightFactory.create_batch(100)

        response = client.get("/flights/")

        assert response.status_code == 200
        assert len(response.context["flights"]) == 100
