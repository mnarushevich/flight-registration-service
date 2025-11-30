from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import FlightForm
from .models import Flight


class FlightListView(ListView):
    model = Flight
    template_name = "flights/flight_list.html"
    context_object_name = "flights"
    ordering = ["-id"]


class FlightDetailView(DetailView):
    model = Flight
    template_name = "flights/flight_detail.html"
    context_object_name = "flight"


class FlightCreateView(CreateView):
    model = Flight
    form_class = FlightForm
    template_name = "flights/flight_form.html"
    success_url = reverse_lazy("flight_list")

    def form_valid(self, form):
        messages.success(self.request, "Flight created successfully!")
        return super().form_valid(form)


class FlightUpdateView(UpdateView):
    model = Flight
    form_class = FlightForm
    template_name = "flights/flight_form.html"
    success_url = reverse_lazy("flight_list")

    def form_valid(self, form):
        messages.success(self.request, "Flight updated successfully!")
        return super().form_valid(form)


class FlightDeleteView(DeleteView):
    model = Flight
    template_name = "flights/flight_confirm_delete.html"
    success_url = reverse_lazy("flight_list")

    def form_valid(self, form):
        messages.success(self.request, "Flight deleted successfully!")
        return super().form_valid(form)
