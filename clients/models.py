from django.db import models
from core.models import TimeStampedModel


class Client(TimeStampedModel):
    identification_number = models.CharField(
        max_length=15,
        unique=True,
        verbose_name="N° de Identificación (DNI/Cédula)",
        help_text="Debe contener exactamente 8 dígitos (DNI)",
    )
    name = models.CharField(max_length=100, verbose_name="Name")
    last_name = models.CharField(max_length=100, verbose_name="Lastname")
    phone = models.CharField(
        max_length=9,
        blank=False,
        null=False,
        unique=True,
        verbose_name="Phone 9 digits",
    )
    email = models.EmailField(
        max_length=100,
        blank=False,
        null=False,
        unique=True,
        verbose_name="Email Address",
    )
    address = models.TextField(
        max_length=200, blank=True, null=True, verbose_name="Address"
    )
    is_active = models.BooleanField(default=True, verbose_name="Is Active")

    class Meta:
        verbose_name = "Client"
        verbose_name_plural = "Clients"
        ordering = ["last_name", "name"]

    def __str__(self):
        return f"{self.last_name}, {self.name} ({self.identification_number})"
