"""
Factory Boy factories for creating test data.

Using factories provides:
- Consistent test data creation
- Easy customization of attributes
- Automatic handling of related objects
- DRY test setup
"""

import factory
from factory.django import DjangoModelFactory

from flights.models import Flight, Passenger


class FlightFactory(DjangoModelFactory):
    """Factory for creating Flight instances."""

    class Meta:
        model = Flight

    origin = factory.Faker("city")
    destination = factory.Faker("city")
    duration = factory.Faker("random_int", min=60, max=720)
    type = factory.Faker("random_element", elements=["Commercial", "Private", "Charter", "Cargo"])
    seats = factory.Faker("random_int", min=50, max=400)

    @classmethod
    def _create(cls, model_class, *args, **kwargs):
        """Ensure origin and destination are different."""
        obj = super()._create(model_class, *args, **kwargs)
        if obj.origin == obj.destination:
            obj.destination = f"{obj.destination} City"
            obj.save()
        return obj


class PassengerFactory(DjangoModelFactory):
    """Factory for creating Passenger instances."""

    class Meta:
        model = Passenger
        skip_postgeneration_save = True

    first_name = factory.Faker("first_name")
    last_name = factory.Faker("last_name")
    nationality = factory.Faker("country")

    @factory.post_generation
    def flights(self, create, extracted, **kwargs):
        """Handle many-to-many flight relationships."""
        if not create:
            return

        if extracted:
            for flight in extracted:
                self.flights.add(flight)
