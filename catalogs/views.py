from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView
from .models import Species
from .forms import SpeciesCreateForm, SpeciesUpdateForm


class SpeciesListView(LoginRequiredMixin, ListView):
    model = Species
    template_name = "catalogs/species/species_list.html"
    context_object_name = "species_list"


class SpeciesCreateView(LoginRequiredMixin, CreateView):
    model = Species
    form_class = SpeciesCreateForm
    template_name = "catalogs/species/species_form.html"
    success_url = reverse_lazy("catalogs:species_list")


class SpeciesUpdateView(LoginRequiredMixin, UpdateView):
    model = Species
    form_class = SpeciesUpdateForm
    template_name = "catalogs/species/species_form.html"
    success_url = reverse_lazy("catalogs:species_list")
