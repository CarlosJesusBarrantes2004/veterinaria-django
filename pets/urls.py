from django.urls import path
from .views import PetListView, PetDetailView, PetCreateView, PetUpdateView

app_name = "pets"

urlpatterns = [
    path("", PetListView.as_view(), name="pet_list"),
    path("<int:pk>/", PetDetailView.as_view(), name="pet_detail"),
    path("add/", PetCreateView.as_view(), name="pet_create"),
    path("<int:pk>/edit/", PetUpdateView.as_view(), name="pet_update"),
]
