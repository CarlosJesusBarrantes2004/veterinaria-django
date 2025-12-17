from django.db import models
from core.models import TimeStampedModel


class Species(TimeStampedModel):
    name = models.CharField(max_length=100, unique=True, verbose_name="Species Name")
    code = models.CharField(max_length=10, unique=True, verbose_name="Code")
    is_active = models.BooleanField(default=True, verbose_name="Is Active")

    class Meta:
        verbose_name = "Species"
        verbose_name_plural = "Species"
        ordering = ["name"]

    def __str__(self):
        return self.name
