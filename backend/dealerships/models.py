from django.db import models
from accounts.models import User


class Dealership(models.Model):

    owner = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="dealership"
    )

    name = models.CharField(
        max_length=100
    )

    location = models.CharField(
        max_length=200
    )

    description = models.TextField(
        blank=True
    )

    is_verified = models.BooleanField(
        default=False
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return self.name