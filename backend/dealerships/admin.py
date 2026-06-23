from django.contrib import admin
from .models import Dealership


@admin.register(Dealership)
class DealershipAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "owner",
        "location",
        "is_verified",
        "created_at",
    )

    list_filter = (
        "is_verified",
        "created_at",
    )

    search_fields = (
        "name",
        "location",
        "owner__username",
    )