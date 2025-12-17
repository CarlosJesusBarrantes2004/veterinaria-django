from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from .models import Client
from pets.models import PetOwnership
from .forms import ClientCreateForm, ClientUpdateForm


class ClientListView(LoginRequiredMixin, ListView):
    model = Client
    context_object_name = "clients"
    template_name = "clients/client_list.html"
    paginate_by = 10


class ClientDetailView(LoginRequiredMixin, DetailView):
    model = Client
    context_object_name = "client"
    template_name = "clients/client_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        current_client = self.object

        associated_pets_data = (
            PetOwnership.objects.filter(client=current_client)
            .select_related("pet")
            .order_by("pet__name")
        )

        context["associated_pets_data"] = associated_pets_data

        return context


class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    form_class = ClientCreateForm
    template_name = "clients/client_form.html"
    success_url = reverse_lazy("clients:client_list")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        if not self.object:
            kwargs["initial"] = {"is_active": True}
        return kwargs


class ClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Client
    form_class = ClientUpdateForm
    template_name = "clients/client_form.html"

    def get_success_url(self):
        return reverse_lazy("clients:client_detail", kwargs={"pk": self.object.pk})
