from django.db import models
from core.models import TimeStampedModel
from pets.models import Pet
from clients.models import Client
from django.contrib.auth import get_user_model

User = get_user_model()


class Appointment(TimeStampedModel):
    client = models.ForeignKey(
        Client, on_delete=models.CASCADE, verbose_name="Client who schedules"
    )
    pet = models.ForeignKey(
        Pet, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Patient"
    )
    veterinarian = models.ForeignKey(
        User, on_delete=models.PROTECT, verbose_name="Assigned physician"
    )

    start_time = models.DateTimeField(verbose_name="Start of quote")
    end_time = models.DateTimeField(verbose_name="End of quote")

    reason = models.CharField(max_length=255, verbose_name="Reason/Service")

    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("CONFIRMED", "Confirmed"),
        ("COMPLETED", "Completed"),
        ("CANCELED", "Canceled"),
        ("MISSED", "Absent"),
    ]
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default="PENDING", verbose_name="Status"
    )

    class Meta:
        verbose_name = "Appointment"
        verbose_name_plural = "Quotes"
        ordering = ["start_time"]

    def __str__(self):
        return f"{self.pet.name}'s appointment with {self.veterinarian.username} at {self.start_time}"


class Hospitalization(TimeStampedModel):
    pet = models.ForeignKey(Pet, on_delete=models.PROTECT, verbose_name="Patient")
    admission_date = models.DateTimeField(verbose_name="Date of admission")
    discharge_date = models.DateTimeField(
        blank=True, null=True, verbose_name="Date of discharge"
    )

    reason = models.TextField(verbose_name="Reason for hospitalization")
    notes = models.TextField(blank=True, null=True, verbose_name="Progress notes")

    is_active = models.BooleanField(default=True, verbose_name="Currently hospitalized")

    class Meta:
        verbose_name = "Hospitalization"
        verbose_name_plural = "Hospitalizations"
        ordering = ["-admission_date"]
