"""
URL configuration for Lemonade API.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include("items.urls")),
    path("api/v1/", include("bookshop.urls")),
]
