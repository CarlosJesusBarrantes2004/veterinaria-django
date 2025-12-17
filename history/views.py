from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Consultation
from .forms import ConsultationForm
from django.shortcuts import get_object_or_404
from scheduling.models import Appointment
from django.db import transaction


class ConsultationListView(LoginRequiredMixin, ListView):
    model = Consultation
    context_object_name = "consultations"
    template_name = "history/consultation_list.html"
    paginate_by = 10


class ConsultationDetailView(LoginRequiredMixin, DetailView):
    model = Consultation
    context_object_name = "consultation"
    template_name = "history/consultation_detail.html"

    def get_queryset(self):
        return Consultation.objects.select_related("pet", "veterinarian")


class ConsultationCreateView(LoginRequiredMixin, CreateView):
    model = Consultation
    form_class = ConsultationForm
    template_name = "history/consultation_form.html"
    success_url = reverse_lazy("history:consultation_list")

    def get_initial(self):
        initial = super().get_initial()

        appointment_id = self.request.GET.get("appointment_id")
        pet_id = self.request.GET.get("pet_id")

        if appointment_id:
            appointment = get_object_or_404(Appointment, pk=appointment_id)

            initial["appointment"] = appointment.pk
            initial["pet"] = appointment.pet.pk
            initial["reason"] = appointment.reason
            initial["veterinarian"] = appointment.veterinarian.pk

        elif pet_id:
            initial["pet"] = pet_id

        if "veterinarian" not in initial:
            initial["veterinarian"] = self.request.user.pk

        return initial

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()

        is_preloaded = self.request.GET.get("pet_id") or self.request.GET.get(
            "appointment_id"
        )
        if is_preloaded:
            kwargs["is_preloaded"] = True

        kwargs["initial"] = self.get_initial()
        return kwargs

    def form_valid(self, form):
        self.object = form.save(commit=False)

        with transaction.atomic():
            response = super().form_valid(form)

            appointment = self.object.appointment

            if appointment and appointment.status != "COMPLETED":
                appointment.status = "COMPLETED"
                appointment.save()

            return response
