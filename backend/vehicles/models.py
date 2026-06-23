from django.db import models
from dealerships.models import Dealership


class Vehicle(models.Model):

    TRANSMISSION_CHOICES = [
        ("AUTOMATIC", "Automatic"),
        ("MANUAL", "Manual"),
    ]

    FUEL_CHOICES = [
        ("PETROL", "Petrol"),
        ("DIESEL", "Diesel"),
        ("HYBRID", "Hybrid"),
        ("ELECTRIC", "Electric"),
    ]


    dealership = models.ForeignKey(
        Dealership,
        on_delete=models.CASCADE,
        related_name="vehicles"
    )


    make = models.CharField(
        max_length=50
    )

    model = models.CharField(
        max_length=50
    )


    year = models.PositiveIntegerField()


    registration_number = models.CharField(
        max_length=20,
        unique=True
    )


    fuel_type = models.CharField(
        max_length=20,
        choices=FUEL_CHOICES
    )


    transmission = models.CharField(
        max_length=20,
        choices=TRANSMISSION_CHOICES
    )


    price_per_day = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )


    is_available = models.BooleanField(
        default=True
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return f"{self.make} {self.model} ({self.year})"