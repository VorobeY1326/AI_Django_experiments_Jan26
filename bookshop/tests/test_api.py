import pytest
from decimal import Decimal
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from bookshop.models import Book, Order, OrderItem


@pytest.fixture
def api_client():
    return APIClient()


@pytest.mark.django_db
def test_books_list_empty(api_client):
    url = reverse("bookshop:book-list")
    response = api_client.get(url)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["items"] == []
    assert data["count"] == 0


@pytest.mark.django_db
def test_books_list_returns_books(api_client):
    book1 = Book.objects.create(
        title="First",
        author="A",
        price=Decimal("10.00"),
    )
    book2 = Book.objects.create(
        title="Second",
        author="B",
        price=Decimal("20.00"),
    )
    url = reverse("bookshop:book-list")
    response = api_client.get(url)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["count"] == 2
    ids = [item["id"] for item in data["items"]]
    assert book1.id in ids
    assert book2.id in ids
    titles = [item["title"] for item in data["items"]]
    assert "First" in titles
    assert "Second" in titles


@pytest.mark.django_db
def test_book_detail_found(api_client):
    book = Book.objects.create(
        title="Detail Book",
        author="Author",
        price=Decimal("15.99"),
        description="A description",
    )
    url = reverse("bookshop:book-detail", kwargs={"pk": book.id})
    response = api_client.get(url)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["id"] == book.id
    assert data["title"] == "Detail Book"
    assert data["author"] == "Author"
    assert data["price"] == "15.99"
    assert data["description"] == "A description"


@pytest.mark.django_db
def test_book_detail_not_found(api_client):
    url = reverse("bookshop:book-detail", kwargs={"pk": 99999})
    response = api_client.get(url)
    assert response.status_code == status.HTTP_404_NOT_FOUND
    data = response.json()
    assert data["error"] == "Not found"


@pytest.mark.django_db
def test_place_order_success(api_client):
    book = Book.objects.create(
        title="Order Book",
        author="X",
        price=Decimal("5.00"),
    )
    url = reverse("bookshop:place-order")
    payload = {
        "customer_name": "Jane",
        "customer_email": "jane@example.com",
        "shipping_address": "123 Main St",
        "items": [{"book_id": book.id, "quantity": 2}],
    }
    response = api_client.post(url, payload, format="json")
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["id"] is not None
    assert data["status"] == "PENDING"
    assert data["customer_name"] == "Jane"
    assert data["customer_email"] == "jane@example.com"
    assert len(data["items"]) == 1
    assert data["items"][0]["book_id"] == book.id
    assert data["items"][0]["quantity"] == 2
    assert data["items"][0]["title"] == "Order Book"
    assert Order.objects.filter(id=data["id"]).exists()
    assert OrderItem.objects.filter(order_id=data["id"]).count() == 1


@pytest.mark.django_db
def test_place_order_validation_error(api_client):
    url = reverse("bookshop:place-order")
    payload = {
        "customer_name": "Bob",
        "shipping_address": "Addr",
        "items": [{"book_id": 1, "quantity": 1}],
    }
    response = api_client.post(url, payload, format="json")
    assert response.status_code == status.HTTP_400_BAD_REQUEST
    data = response.json()
    assert "error" in data or "Validation failed" in str(data.get("detail", ""))


@pytest.mark.django_db
def test_place_order_missing_book_id_returns_400(api_client):
    url = reverse("bookshop:place-order")
    payload = {
        "customer_name": "C",
        "customer_email": "c@e.com",
        "shipping_address": "A",
        "items": [{"book_id": 99999, "quantity": 1}],
    }
    response = api_client.post(url, payload, format="json")
    assert response.status_code == status.HTTP_400_BAD_REQUEST
    data = response.json()
    assert "missing_book_ids" in data
    assert 99999 in data["missing_book_ids"]


@pytest.mark.django_db
def test_place_order_empty_items_returns_400(api_client):
    url = reverse("bookshop:place-order")
    payload = {
        "customer_name": "C",
        "customer_email": "c@e.com",
        "shipping_address": "A",
        "items": [],
    }
    response = api_client.post(url, payload, format="json")
    assert response.status_code == status.HTTP_400_BAD_REQUEST
