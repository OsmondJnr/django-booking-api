import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import transaction

from .models import Slot, Booking


def available_slots(request):
    slots = Slot.objects.filter(available=True)

    data = []

    for slot in slots:
        data.append({
            "id": slot.id,
            "time": slot.time
        })

    return JsonResponse({
        "available_slots": data
    })


@csrf_exempt
def create_booking(request):

    if request.method != "POST":
        return JsonResponse(
            {"error": "POST method required"},
            status=405
        )

    body = json.loads(request.body)

    slot_id = body.get("slot_id")
    user_name = body.get("user_name")

    if not slot_id or not user_name:
        return JsonResponse(
            {"error": "slot_id and user_name are required"},
            status=400
        )

    try:
        with transaction.atomic():

            slot = Slot.objects.select_for_update().get(
                id=slot_id
            )

            if not slot.available:
                return JsonResponse(
                    {"error": "Slot already booked"},
                    status=409
                )

            booking = Booking.objects.create(
                slot=slot,
                user_name=user_name
            )

            slot.available = False
            slot.save()

    except Slot.DoesNotExist:
        return JsonResponse(
            {"error": "Slot not found"},
            status=404
        )

    return JsonResponse(
        {
            "message": "Booking created successfully",
            "booking_id": booking.id
        },
        status=201
    )


@csrf_exempt
def delete_booking(request, booking_id):

    if request.method != "DELETE":
        return JsonResponse(
            {"error": "DELETE method required"},
            status=405
        )

    try:
        booking = Booking.objects.get(id=booking_id)

    except Booking.DoesNotExist:
        return JsonResponse(
            {"error": "Booking not found"},
            status=404
        )

    slot = booking.slot

    slot.available = True
    slot.save()

    booking.delete()

    return JsonResponse({
        "message": "Booking deleted successfully"
    })