import pytest
from decimal import Decimal
from datetime import datetime

from pydantic import ValidationError

from bookshop.models import Book
from bookshop.schemas import (
    BookResponse,
    BookListResponse,
    OrderCreate,
    OrderItemCreate,
    OrderResponse,
    OrderItemResponse,
)


@pytest.mark.django_db
def test_book_response_from_attributes():
    book = Book.objects.create(
        title="Schema Test",
        author="Author",
        price=Decimal("12.50"),
        description="Desc",
    )
    out = BookResponse.model_validate(book)
    assert out.id == book.id
    assert out.title == "Schema Test"
    assert out.author == "Author"
    assert out.price == Decimal("12.50")
    assert out.description == "Desc"
    assert out.created_at == book.created_at
    assert out.updated_at == book.updated_at


def test_book_list_response():
    item = BookResponse(
        id=1,
        title="T",
        author="A",
        price=Decimal("1.00"),
        description="",
        created_at=datetime(2025, 1, 1),
        updated_at=datetime(2025, 1, 1),
    )
    payload = BookListResponse(items=[item], count=1)
    data = payload.model_dump(mode="json")
    assert data == {
        "items": [
            {
                "id": 1,
                "title": "T",
                "author": "A",
                "price": "1.00",
                "description": "",
                "created_at": "2025-01-01T00:00:00",
                "updated_at": "2025-01-01T00:00:00",
            }
        ],
        "count": 1,
    }


def test_order_create_valid():
    payload = OrderCreate(
        customer_name="Jane",
        customer_email="j@e.com",
        shipping_address="Addr",
        items=[OrderItemCreate(book_id=1, quantity=2)],
    )
    assert payload.items[0].quantity == 2
    assert payload.items[0].book_id == 1


def test_order_create_rejects_negative_quantity():
    with pytest.raises(ValidationError):
        OrderCreate(
            customer_name="J",
            customer_email="j@e.com",
            shipping_address="A",
            items=[OrderItemCreate(book_id=1, quantity=0)],
        )


def test_order_response_structure():
    created = datetime(2025, 1, 1)
    payload = OrderResponse(
        id=1,
        status="PENDING",
        customer_name="J",
        customer_email="j@e.com",
        shipping_address="A",
        items=[OrderItemResponse(book_id=1, quantity=1, title="Book")],
        created_at=created,
        updated_at=created,
    )
    data = payload.model_dump(mode="json")
    assert data == {
        "id": 1,
        "status": "PENDING",
        "customer_name": "J",
        "customer_email": "j@e.com",
        "shipping_address": "A",
        "items": [
            {
                "book_id": 1,
                "quantity": 1,
                "title": "Book",
            }
        ],
        "created_at": "2025-01-01T00:00:00",
        "updated_at": "2025-01-01T00:00:00",
    }
