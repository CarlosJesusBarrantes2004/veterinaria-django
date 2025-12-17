from django.urls import path
from .views import SpeciesListView, SpeciesCreateView, SpeciesUpdateView

app_name = "catalogs"

urlpatterns = [
    path("species/", SpeciesListView.as_view(), name="species_list"),
    path("species/add/", SpeciesCreateView.as_view(), name="species_create"),
    path("species/<int:pk>/edit/", SpeciesUpdateView.as_view(), name="species_update"),
]
