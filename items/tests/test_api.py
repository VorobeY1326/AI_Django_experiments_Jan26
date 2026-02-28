import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from items.models import Item


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def sample_item(db):
    return Item.objects.create(name="Sample", description="For tests", is_active=True)


@pytest.mark.django_db
def test_list_empty(api_client):
    url = reverse("items:item-list")
    response = api_client.get(url)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["items"] == []
    assert data["count"] == 0


@pytest.mark.django_db
def test_list_returns_items(api_client, sample_item):
    url = reverse("items:item-list")
    response = api_client.get(url)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["count"] == 1
    assert data["items"][0]["name"] == "Sample"
    assert data["items"][0]["id"] == sample_item.id


@pytest.mark.django_db
def test_create_item(api_client):
    url = reverse("items:item-list")
    payload = {"name": "New Item", "description": "Created via API"}
    response = api_client.post(url, payload, format="json")
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["name"] == "New Item"
    assert data["description"] == "Created via API"
    assert data["is_active"] is True
    assert "id" in data
    assert "created_at" in data
    assert Item.objects.filter(name="New Item").exists()


@pytest.mark.django_db
def test_get_detail(api_client, sample_item):
    url = reverse("items:item-detail", kwargs={"pk": sample_item.id})
    response = api_client.get(url)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["id"] == sample_item.id
    assert data["name"] == "Sample"


@pytest.mark.django_db
def test_get_detail_404(api_client):
    url = reverse("items:item-detail", kwargs={"pk": 99999})
    response = api_client.get(url)
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json()["error"] == "Not found"


@pytest.mark.django_db
def test_patch_item(api_client, sample_item):
    url = reverse("items:item-detail", kwargs={"pk": sample_item.id})
    response = api_client.patch(url, {"name": "Updated"}, format="json")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["name"] == "Updated"
    sample_item.refresh_from_db()
    assert sample_item.name == "Updated"


@pytest.mark.django_db
def test_delete_item(api_client, sample_item):
    url = reverse("items:item-detail", kwargs={"pk": sample_item.id})
    response = api_client.delete(url)
    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert not Item.objects.filter(pk=sample_item.id).exists()
