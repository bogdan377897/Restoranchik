from django.contrib import admin
from .models import TableReservation


@admin.register(TableReservation)
class TableReservationAdmin(admin.ModelAdmin):
    list_display = (
        "guest_name",
        "reservation_date",
        "reservation_time",
        "guests_count",
        "guest_phone",
        "status",
    )
    list_filter = ("status", "reservation_date")
    list_editable = ("status",)
    search_fields = ("guest_name", "guest_phone", "guest_email")