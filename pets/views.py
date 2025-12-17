from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from .models import Pet, PetOwnership
from .forms import PetCreateForm, PetUpdateForm


class PetListView(LoginRequiredMixin, ListView):
    model = Pet
    context_object_name = "pets"
    template_name = "pets/pet_list.html"
    paginate_by = 10


class PetDetailView(LoginRequiredMixin, DetailView):
    model = Pet
    context_object_name = "pet"
    template_name = "pets/pet_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["owners_data"] = (
            PetOwnership.objects.filter(pet=self.object)
            .select_related("client")
            .order_by("role")
        )
        return context


class PetCreateView(LoginRequiredMixin, CreateView):
    model = Pet
    form_class = PetCreateForm
    template_name = "pets/pet_form.html"
    success_url = reverse_lazy("pets:pet_list")

    def form_valid(self, form):
        self.object = form.save(commit=False)

        with transaction.atomic():
            response = super().form_valid(form)
            pet = self.object

            primary_owner = form.cleaned_data.get("primary_owner")
            emergency_contact = form.cleaned_data.get("emergency_contact")

            PetOwnership.objects.create(pet=pet, client=primary_owner, role="OWNER")

            if emergency_contact:
                if primary_owner != emergency_contact:
                    PetOwnership.objects.create(
                        pet=pet, client=emergency_contact, role="EMERGENCY"
                    )

            return response


class PetUpdateView(LoginRequiredMixin, UpdateView):
    model = Pet
    form_class = PetUpdateForm
    template_name = "pets/pet_form.html"

    def get_success_url(self):
        return reverse_lazy("pets:pet_detail", kwargs={"pk": self.object.pk})

    def get_initial(self):
        initial = super().get_initial()

        ownerships = PetOwnership.objects.filter(pet=self.object).select_related(
            "client"
        )

        for ownership in ownerships:
            if ownership.role == "OWNER":
                initial["primary_owner"] = ownership.client
            elif ownership.role == "EMERGENCY":
                initial["emergency_contact"] = ownership.client

        return initial

    def form_valid(self, form):
        with transaction.atomic():
            response = super().form_valid(form)
            pet = self.object

            primary_owner = form.cleaned_data.get("primary_owner")
            emergency_contact = form.cleaned_data.get("emergency_contact")

            PetOwnership.objects.filter(pet=pet).delete()

            PetOwnership.objects.create(pet=pet, client=primary_owner, role="OWNER")

            if emergency_contact and primary_owner != emergency_contact:
                PetOwnership.objects.create(
                    pet=pet, client=emergency_contact, role="EMERGENCY"
                )

            return response
