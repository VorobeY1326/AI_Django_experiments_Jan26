from django.urls import path

from . import views

app_name = "items"

urlpatterns = [
    path("items/", views.ItemListCreateView.as_view(), name="item-list"),
    path("items/<int:pk>/", views.ItemDetailView.as_view(), name="item-detail"),
]
