from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Appointment
from .forms import AppointmentForm
from history.models import Consultation


class AppointmentListView(LoginRequiredMixin, ListView):
    model = Appointment
    context_object_name = "appointments"
    template_name = "scheduling/appointment_list.html"
    queryset = Appointment.objects.filter(status__in=["PENDING", "CONFIRMED"]).order_by(
        "start_time"
    )


class AppointmentDetailView(LoginRequiredMixin, DetailView):
    model = Appointment
    context_object_name = "appointment"
    template_name = "scheduling/appointment_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        try:
            context["consultation_exists"] = Consultation.objects.get(
                appointment=self.object
            )
        except:
            context["consultation_exists"] = None

        return context


class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "scheduling/appointment_form.html"
    success_url = reverse_lazy("scheduling:appointment_list")


class AppointmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "scheduling/appointment_form.html"
    success_url = reverse_lazy("scheduling:appointment_list")
