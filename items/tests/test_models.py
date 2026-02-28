import pytest
from django.utils import timezone

from items.models import Item


@pytest.mark.django_db
def test_item_create():
    item = Item.objects.create(name="Test Item", description="A test")
    assert item.id is not None
    assert item.name == "Test Item"
    assert item.description == "A test"
    assert item.is_active is True
    assert item.created_at <= timezone.now()
    assert item.updated_at <= timezone.now()


@pytest.mark.django_db
def test_item_str():
    item = Item.objects.create(name="Hello")
    assert str(item) == "Hello"
