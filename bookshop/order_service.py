"""Order creation business logic."""

from django.db import transaction

from bookshop.models import Book, Order, OrderItem
from bookshop.schemas import OrderCreate


class OrderCreationError(Exception):
    """Raised when order creation validation fails."""

    def __init__(self, *, message: str, missing_book_ids: list[int] | None = None):
        super().__init__(message)
        self.message = message
        self.missing_book_ids = missing_book_ids or []


class OrderCreationService:
    """Creates orders from validated payloads."""

    def place_order(self, payload: OrderCreate) -> Order:
        if not payload.items:
            raise OrderCreationError(
                message="At least one line item is required",
            )
        book_ids = [item.book_id for item in payload.items]
        existing_ids = set(
            Book.objects.filter(id__in=book_ids).values_list("id", flat=True)
        )
        missing = [bid for bid in book_ids if bid not in existing_ids]
        if missing:
            raise OrderCreationError(
                message="Unknown book ids",
                missing_book_ids=missing,
            )
        with transaction.atomic():
            order = Order.objects.create(
                customer_name=payload.customer_name,
                customer_email=payload.customer_email,
                shipping_address=payload.shipping_address,
            )
            for item in payload.items:
                OrderItem.objects.create(
                    order=order,
                    book_id=item.book_id,
                    quantity=item.quantity,
                )
        return order
