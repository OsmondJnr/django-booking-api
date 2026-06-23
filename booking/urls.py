from django.urls import path
from . import views

urlpatterns = [
    path(
        "available-slots/",
        views.available_slots,
        name="available-slots"
    ),
    path(
        "bookings/",
        views.create_booking,
        name="create-booking"
    ),
    path(
        "bookings/<int:booking_id>/",
        views.delete_booking,
        name="delete-booking"
    ),
]