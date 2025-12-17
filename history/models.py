from django.db import models
from core.models import TimeStampedModel
from pets.models import Pet
from django.contrib.auth import get_user_model
from scheduling.models import Appointment

User = get_user_model()


class Consultation(TimeStampedModel):
    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.PROTECT,
        null=False,
        blank=False,
        verbose_name="Related quote",
    )
    pet = models.ForeignKey(Pet, on_delete=models.PROTECT, verbose_name="Patient")
    veterinarian = models.ForeignKey(
        User, on_delete=models.PROTECT, verbose_name="Responsible Veterinarian"
    )

    reason = models.CharField(max_length=255, verbose_name="Reason for consultation")
    diagnosis = models.TextField(
        blank=False, null=False, verbose_name="Diagnosis (ICD-10 if applicable)"
    )
    treatment = models.TextField(
        blank=False, null=False, verbose_name="Treatment / Medical Plan"
    )

    weight_kg = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        blank=False,
        null=False,
        verbose_name="Weight (kg)",
    )
    temperature = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        blank=False,
        null=False,
        verbose_name="Temperature (°C)",
    )

    EVENT_CHOICES = [
        ("CONS", "General Consultation"),
        ("SURG", "Surgery"),
        ("VACC", "Rapid Vaccination"),
        ("CHECK", "Checkup"),
    ]
    event_type = models.CharField(
        max_length=5, choices=EVENT_CHOICES, default="CONS", verbose_name="Event Type"
    )

    class Meta:
        verbose_name = "Consultation"
        verbose_name_plural = "Consultations"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Consultation of {self.pet.name} {(self.get_event_type_display())}"


class AttachedDocuments(TimeStampedModel):
    consultation = models.ForeignKey(
        Consultation, on_delete=models.CASCADE, verbose_name="Related query"
    )
    document = models.FileField(upload_to="pet_documents/", verbose_name="File")
    description = models.CharField(
        max_length=255, blank=True, null=True, verbose_name="File Description"
    )

    DOC_CHOICES = [
        ("RAD", "Radiography"),
        ("LAB", "Laboratory result"),
        ("US", "Ultrasound scan"),
        ("OTH", "Another document"),
    ]
    document_type = models.CharField(
        max_length=3, choices=DOC_CHOICES, default="OTH", verbose_name="Document Type"
    )

    class Meta:
        verbose_name = "Attached document"
        verbose_name_plural = "Attached documents"

    def __str__(self):
        return f"{self.get_document_type_display()} for {self.consultation.pet.name}"
