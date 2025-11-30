from django import forms

from .models import Flight


class FlightForm(forms.ModelForm):
    class Meta:
        model = Flight
        fields = ["origin", "destination", "duration", "type", "seats"]
        widgets = {
            "origin": forms.TextInput(
                attrs={"class": "form-input", "placeholder": "e.g., New York"}
            ),
            "destination": forms.TextInput(
                attrs={"class": "form-input", "placeholder": "e.g., London"}
            ),
            "duration": forms.NumberInput(
                attrs={"class": "form-input", "placeholder": "Duration in minutes"}
            ),
            "type": forms.TextInput(
                attrs={"class": "form-input", "placeholder": "e.g., Commercial, Private"}
            ),
            "seats": forms.NumberInput(
                attrs={"class": "form-input", "placeholder": "Number of seats"}
            ),
        }
