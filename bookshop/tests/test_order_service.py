import pytest
from decimal import Decimal

from bookshop.models import Book, Order
from bookshop.schemas import OrderCreate, OrderItemCreate
from bookshop.order_service import OrderCreationError, OrderCreationService


@pytest.mark.django_db
def test_place_order_creates_order_and_items():
    book1 = Book.objects.create(
        title="Book One",
        author="Author A",
        price=Decimal("10.00"),
    )
    book2 = Book.objects.create(
        title="Book Two",
        author="Author B",
        price=Decimal("20.00"),
    )
    payload = OrderCreate(
        customer_name="Jane",
        customer_email="jane@example.com",
        shipping_address="123 Main St",
        items=[
            OrderItemCreate(book_id=book1.id, quantity=2),
            OrderItemCreate(book_id=book2.id, quantity=1),
        ],
    )
    order = OrderCreationService().place_order(payload)
    assert order.customer_name == "Jane"
    assert order.customer_email == "jane@example.com"
    assert order.shipping_address == "123 Main St"
    assert order.status == "PENDING"
    assert order.orderitem_set.count() == 2
    items = list(order.orderitem_set.order_by("book_id"))
    assert items[0].book_id == book1.id and items[0].quantity == 2
    assert items[1].book_id == book2.id and items[1].quantity == 1


@pytest.mark.django_db
def test_place_order_missing_book_id_raises():
    book = Book.objects.create(
        title="Only",
        author="A",
        price=Decimal("1.00"),
    )
    payload = OrderCreate(
        customer_name="Bob",
        customer_email="bob@example.com",
        shipping_address="Addr",
        items=[
            OrderItemCreate(book_id=book.id, quantity=1),
            OrderItemCreate(book_id=999, quantity=1),
        ],
    )
    with pytest.raises(OrderCreationError) as exc_info:
        OrderCreationService().place_order(payload)
    assert 999 in exc_info.value.missing_book_ids
    assert Order.objects.count() == 0


@pytest.mark.django_db
def test_place_order_empty_items_raises():
    payload = OrderCreate(
        customer_name="C",
        customer_email="c@e.com",
        shipping_address="A",
        items=[],
    )
    with pytest.raises(OrderCreationError):
        OrderCreationService().place_order(payload)
    assert Order.objects.count() == 0


@pytest.mark.django_db
def test_place_order_all_missing_book_ids():
    payload = OrderCreate(
        customer_name="C",
        customer_email="c@e.com",
        shipping_address="A",
        items=[
            OrderItemCreate(book_id=888, quantity=1),
            OrderItemCreate(book_id=999, quantity=2),
        ],
    )
    with pytest.raises(OrderCreationError) as exc_info:
        OrderCreationService().place_order(payload)
    assert 888 in exc_info.value.missing_book_ids
    assert 999 in exc_info.value.missing_book_ids
    assert Order.objects.count() == 0
