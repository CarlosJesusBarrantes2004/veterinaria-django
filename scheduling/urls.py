from django.urls import path
from .views import (
    AppointmentListView,
    AppointmentDetailView,
    AppointmentCreateView,
    AppointmentUpdateView,
)

app_name = "scheduling"

urlpatterns = [
    path("appointments/", AppointmentListView.as_view(), name="appointment_list"),
    path(
        "appointments/<int:pk>/",
        AppointmentDetailView.as_view(),
        name="appointment_detail",
    ),
    path(
        "appointments/add/", AppointmentCreateView.as_view(), name="appointment_create"
    ),
    path(
        "appointment/<int:pk>/edit/",
        AppointmentUpdateView.as_view(),
        name="appointment_update",
    ),
]
