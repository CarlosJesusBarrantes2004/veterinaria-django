from django.urls import path
from .views import ConsultationListView, ConsultationDetailView, ConsultationCreateView

app_name = "history"

urlpatterns = [
    path("consultations/", ConsultationListView.as_view(), name="consultation_list"),
    path(
        "consultations/<int:pk>/",
        ConsultationDetailView.as_view(),
        name="consultation_detail",
    ),
    path(
        "consultations/add/",
        ConsultationCreateView.as_view(),
        name="consultation_create",
    ),
]
