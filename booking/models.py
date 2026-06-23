from django.db import models


class Slot(models.Model):
    time = models.DateTimeField()
    available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.time}"
    


class Booking(models.Model):
    slot = models.OneToOneField(
        Slot,
        on_delete=models.CASCADE
    )

    user_name = models.CharField(max_length=100)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user_name} -> {self.slot}"