from django.urls import path
from .views import ClientListView, ClientDetailView, ClientCreateView, ClientUpdateView

app_name = "clients"

urlpatterns = [
    path("", ClientListView.as_view(), name="client_list"),
    path("<int:pk>/", ClientDetailView.as_view(), name="client_detail"),
    path("add/", ClientCreateView.as_view(), name="client_create"),
    path("<int:pk>/edit/", ClientUpdateView.as_view(), name="client_update"),
]
