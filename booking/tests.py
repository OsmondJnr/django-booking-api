import json
import threading

from django.test import TransactionTestCase, Client
from .models import Slot, Booking
from django.db import connection


class BookingTests(TransactionTestCase):

    def setUp(self):
        Slot.objects.create(
            time="2026-06-22T09:00:00Z"
        )

    def test_slot_creation(self):
        self.assertEqual(
            Slot.objects.count(),
            1
        )

    def test_only_one_booking_can_succeed(self):

        slot = Slot.objects.create(
        time="2026-06-23T09:00:00Z"
        )

        responses = []

        def attempt_booking(user_number):

            client = Client()

            response = client.post(
                "/bookings/",
                data=json.dumps({
                    "slot_id": slot.id,
                    "user_name": f"user_{user_number}"
                }),
                content_type="application/json"
            )

            responses.append(response.status_code)

            connection.close()

        threads = []

        for i in range(5):
            t = threading.Thread(
                target=attempt_booking,
                args=(i,)
            )
            threads.append(t)

        for t in threads:
            t.start()

        for t in threads:
            t.join()

        success_count = responses.count(201)

        self.assertEqual(
            Booking.objects.count(),
            1
        )

        self.assertEqual(
            success_count,
            1
        )
