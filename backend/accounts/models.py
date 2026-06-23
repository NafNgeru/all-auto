from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    CLIENT = "CLIENT"
    DEALERSHIP = "DEALERSHIP"
    ADMIN = "ADMIN"

    ROLE_CHOICES = [
        (CLIENT, "Client"),
        (DEALERSHIP, "Dealership"),
        (ADMIN, "Admin"),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=CLIENT
    )

    phone_number = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )


    is_approved = models.BooleanField(
        default=False
    )


    def __str__(self):
        return f"{self.username} - {self.role}"