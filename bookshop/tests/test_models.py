import pytest
from decimal import Decimal
from django.utils import timezone

from bookshop.models import Book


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
