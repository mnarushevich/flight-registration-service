from django.urls import path

from .views import (
    FlightCreateView,
    FlightDeleteView,
    FlightDetailView,
    FlightListView,
    FlightUpdateView,
)

urlpatterns = [
    path("", FlightListView.as_view(), name="flight_list"),
    path("<int:pk>/", FlightDetailView.as_view(), name="flight_detail"),
    path("create/", FlightCreateView.as_view(), name="flight_create"),
    path("<int:pk>/update/", FlightUpdateView.as_view(), name="flight_update"),
    path("<int:pk>/delete/", FlightDeleteView.as_view(), name="flight_delete"),
]
