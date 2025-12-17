from django.db import models
from core.models import TimeStampedModel
from catalogs.models import Species
from clients.models import Client


class PetOwnership(TimeStampedModel):
    pet = models.ForeignKey("Pet", on_delete=models.CASCADE, verbose_name="Pet")
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name="Client")

    ROLE_CHOICES = [("OWNER", "Owner"), ("EMERGENCY", "Emergency Contact")]
    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default="OWNER",
        verbose_name="Role of Possession",
    )

    class Meta:
        verbose_name = "Possession Relationship"
        verbose_name_plural = "Possession Relationships"
        unique_together = ("pet", "client", "role")

    def __str__(self):
        return f"{self.client.name} is {self.get_role_display()} of {self.pet.name}"


class Pet(TimeStampedModel):
    name = models.CharField(max_length=100, verbose_name="Pet Name")

    species = models.ForeignKey(
        Species, on_delete=models.PROTECT, verbose_name="Species"
    )
    breed = models.CharField(
        max_length=100, blank=True, null=True, verbose_name="Breed"
    )

    date_of_birth = models.DateField(
        blank=True, null=True, verbose_name="Date of Birth"
    )

    GENDER_CHOICES = [("M", "Male"), ("F", "Female")]
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, verbose_name="Sex")
    color = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        verbose_name="Color/Distinguishing Features",
    )

    owners = models.ManyToManyField(
        Client, through="PetOwnerShip", verbose_name="Owners and Contacts"
    )
    is_active = models.BooleanField(default=True, verbose_name="Is Active")

    @property
    def primary_owner(self):
        ownership = self.petownership_set.filter(role="OWNER").first()
        return ownership.client if ownership else None

    class Meta:
        verbose_name = "Pet"
        verbose_name = "Pets"
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.species.name})"
