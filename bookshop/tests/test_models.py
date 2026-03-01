import pytest
from decimal import Decimal
from django.utils import timezone

from bookshop.models import Book, Order, OrderItem


@pytest.mark.django_db
def test_book_create():
    book = Book.objects.create(
        title="Test Book",
        author="Test Author",
        price=Decimal("19.99"),
        description="A test description",
    )
    assert book.id is not None
    assert book.title == "Test Book"
    assert book.author == "Test Author"
    assert book.price == Decimal("19.99")
    assert book.description == "A test description"
    assert book.created_at <= timezone.now()
    assert book.updated_at <= timezone.now()


@pytest.mark.django_db
def test_book_description_optional():
    book = Book.objects.create(
        title="Minimal",
        author="Author",
        price=Decimal("9.99"),
        description="",
    )
    assert book.id is not None
    assert book.description == ""


@pytest.mark.django_db
def test_book_str():
    book = Book.objects.create(
        title="Hello World",
        author="Someone",
        price=Decimal("0.00"),
    )
    assert str(book) == "Hello World"


@pytest.mark.django_db
def test_order_create():
    order = Order.objects.create(
        status="PENDING",
        customer_name="Jane Doe",
        customer_email="jane@example.com",
        shipping_address="123 Main St",
    )
    assert order.id is not None
    assert order.status == "PENDING"
    assert order.customer_name == "Jane Doe"
    assert order.customer_email == "jane@example.com"
    assert order.shipping_address == "123 Main St"
    assert order.created_at <= timezone.now()
    assert order.updated_at <= timezone.now()


@pytest.mark.django_db
def test_order_default_status():
    order = Order.objects.create(
        customer_name="Bob",
        customer_email="bob@example.com",
        shipping_address="456 Oak Ave",
    )
    assert order.status == "PENDING"


@pytest.mark.django_db
def test_order_str():
    order = Order.objects.create(
        customer_name="Alice",
        customer_email="alice@example.com",
        shipping_address="789 Elm St",
    )
    assert str(order) == f"Order #{order.id}"


@pytest.mark.django_db
def test_order_item_create():
    book = Book.objects.create(
        title="A Book",
        author="Author",
        price=Decimal("10.00"),
    )
    order = Order.objects.create(
        customer_name="C",
        customer_email="c@e.com",
        shipping_address="Addr",
    )
    order_item = OrderItem.objects.create(order=order, book=book, quantity=2)
    assert order_item.order_id == order.id
    assert order_item.book_id == book.id
    assert order_item.quantity == 2


@pytest.mark.django_db
def test_order_item_str():
    book = Book.objects.create(
        title="X",
        author="Y",
        price=Decimal("1.00"),
    )
    order = Order.objects.create(
        customer_name="C",
        customer_email="c@e.com",
        shipping_address="Addr",
    )
    order_item = OrderItem.objects.create(order=order, book=book, quantity=3)
    s = str(order_item)
    assert s == "X x 3"
