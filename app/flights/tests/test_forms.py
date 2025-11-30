"""
Unit tests for Flight app forms.

These tests verify:
- Form validation logic
- Form field configurations
- Form widget attributes
- Form error handling
"""

import pytest

from flights.forms import FlightForm
from flights.models import Flight


@pytest.mark.unit
class TestFlightForm:
    """Test cases for the FlightForm."""

    # ========================================================================
    # Valid Data Tests
    # ========================================================================

    def test_form_valid_with_complete_data(self, flight_data):
        """Test that the form is valid with all required fields."""
        form = FlightForm(data=flight_data)
        assert form.is_valid(), f"Form errors: {form.errors}"

    def test_form_creates_flight(self, db, flight_data):
        """Test that a valid form creates a Flight instance."""
        form = FlightForm(data=flight_data)
        assert form.is_valid()

        flight = form.save()

        assert flight.pk is not None
        assert flight.origin == flight_data["origin"]
        assert flight.destination == flight_data["destination"]
        assert flight.duration == flight_data["duration"]
        assert flight.type == flight_data["type"]
        assert flight.seats == flight_data["seats"]

    def test_form_updates_existing_flight(self, flight, flight_data):
        """Test that the form updates an existing Flight instance."""
        form = FlightForm(data=flight_data, instance=flight)
        assert form.is_valid()

        updated_flight = form.save()

        assert updated_flight.pk == flight.pk
        assert updated_flight.origin == flight_data["origin"]
        assert updated_flight.destination == flight_data["destination"]

    # ========================================================================
    # Required Field Tests
    # ========================================================================

    def test_form_invalid_without_origin(self, flight_data):
        """Test that origin field is required."""
        flight_data["origin"] = ""
        form = FlightForm(data=flight_data)

        assert not form.is_valid()
        assert "origin" in form.errors

    def test_form_invalid_without_destination(self, flight_data):
        """Test that destination field is required."""
        flight_data["destination"] = ""
        form = FlightForm(data=flight_data)

        assert not form.is_valid()
        assert "destination" in form.errors

    def test_form_invalid_without_duration(self, flight_data):
        """Test that duration field is required."""
        flight_data["duration"] = ""
        form = FlightForm(data=flight_data)

        assert not form.is_valid()
        assert "duration" in form.errors

    def test_form_invalid_without_type(self, flight_data):
        """Test that type field is required."""
        flight_data["type"] = ""
        form = FlightForm(data=flight_data)

        assert not form.is_valid()
        assert "type" in form.errors

    def test_form_invalid_without_seats(self, flight_data):
        """Test that seats field is required."""
        flight_data["seats"] = ""
        form = FlightForm(data=flight_data)

        assert not form.is_valid()
        assert "seats" in form.errors

    # ========================================================================
    # Field Type Validation Tests
    # ========================================================================

    def test_form_invalid_with_non_integer_duration(self, flight_data):
        """Test that duration must be an integer."""
        flight_data["duration"] = "not-a-number"
        form = FlightForm(data=flight_data)

        assert not form.is_valid()
        assert "duration" in form.errors

    def test_form_invalid_with_non_integer_seats(self, flight_data):
        """Test that seats must be an integer."""
        flight_data["seats"] = "many"
        form = FlightForm(data=flight_data)

        assert not form.is_valid()
        assert "seats" in form.errors

    def test_form_valid_with_zero_duration(self, flight_data):
        """Test that zero duration is technically valid (model allows it)."""
        flight_data["duration"] = 0
        form = FlightForm(data=flight_data)

        # The form allows 0, business validation could be added if needed
        assert form.is_valid()

    def test_form_valid_with_zero_seats(self, flight_data):
        """Test that zero seats is technically valid (model allows it)."""
        flight_data["seats"] = 0
        form = FlightForm(data=flight_data)

        assert form.is_valid()

    # ========================================================================
    # Field Configuration Tests
    # ========================================================================

    def test_form_has_all_expected_fields(self):
        """Test that the form includes all expected fields."""
        form = FlightForm()
        expected_fields = ["origin", "destination", "duration", "type", "seats"]

        for field in expected_fields:
            assert field in form.fields, f"Field '{field}' not in form"

    def test_form_field_count(self):
        """Test that the form has exactly the expected number of fields."""
        form = FlightForm()
        assert len(form.fields) == 5

    def test_form_model_is_flight(self):
        """Test that the form's model is Flight."""
        form = FlightForm()
        assert form._meta.model == Flight

    # ========================================================================
    # Widget Attribute Tests
    # ========================================================================

    def test_origin_field_has_form_input_class(self):
        """Test that origin field has the form-input CSS class."""
        form = FlightForm()
        widget_attrs = form.fields["origin"].widget.attrs

        assert "class" in widget_attrs
        assert "form-input" in widget_attrs["class"]

    def test_destination_field_has_form_input_class(self):
        """Test that destination field has the form-input CSS class."""
        form = FlightForm()
        widget_attrs = form.fields["destination"].widget.attrs

        assert "class" in widget_attrs
        assert "form-input" in widget_attrs["class"]

    def test_origin_field_has_placeholder(self):
        """Test that origin field has a placeholder."""
        form = FlightForm()
        widget_attrs = form.fields["origin"].widget.attrs

        assert "placeholder" in widget_attrs

    def test_destination_field_has_placeholder(self):
        """Test that destination field has a placeholder."""
        form = FlightForm()
        widget_attrs = form.fields["destination"].widget.attrs

        assert "placeholder" in widget_attrs

    def test_duration_field_has_placeholder(self):
        """Test that duration field has a placeholder."""
        form = FlightForm()
        widget_attrs = form.fields["duration"].widget.attrs

        assert "placeholder" in widget_attrs

    def test_seats_field_has_placeholder(self):
        """Test that seats field has a placeholder."""
        form = FlightForm()
        widget_attrs = form.fields["seats"].widget.attrs

        assert "placeholder" in widget_attrs

    # ========================================================================
    # Edge Case Tests
    # ========================================================================

    def test_form_with_very_long_origin(self, flight_data):
        """Test that origin exceeding max_length is invalid."""
        flight_data["origin"] = "A" * 100  # Exceeds max_length of 64
        form = FlightForm(data=flight_data)

        assert not form.is_valid()
        assert "origin" in form.errors

    def test_form_with_very_long_destination(self, flight_data):
        """Test that destination exceeding max_length is invalid."""
        flight_data["destination"] = "B" * 100
        form = FlightForm(data=flight_data)

        assert not form.is_valid()
        assert "destination" in form.errors

    def test_form_with_very_long_type(self, flight_data):
        """Test that type exceeding max_length is invalid."""
        flight_data["type"] = "C" * 100
        form = FlightForm(data=flight_data)

        assert not form.is_valid()
        assert "type" in form.errors

    def test_form_with_negative_duration(self, flight_data):
        """Test form behavior with negative duration (model allows it)."""
        flight_data["duration"] = -100
        form = FlightForm(data=flight_data)

        # ModelForm doesn't add min value validation by default
        # This test documents current behavior
        assert form.is_valid()

    def test_form_with_large_seats_value(self, flight_data):
        """Test form with a large seats value."""
        flight_data["seats"] = 1000000
        form = FlightForm(data=flight_data)

        assert form.is_valid()

    def test_form_preserves_data_on_validation_error(self, flight_data):
        """Test that form preserves entered data when validation fails."""
        flight_data["duration"] = "invalid"
        form = FlightForm(data=flight_data)

        assert not form.is_valid()
        # Other fields should still have their values
        assert form.data["origin"] == flight_data["origin"]
        assert form.data["destination"] == flight_data["destination"]
