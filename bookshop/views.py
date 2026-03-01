"""API views for bookshop. Uses DRF APIView + Pydantic (no DRF serializers)."""

import logging

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response

from .models import Book
from .schemas import (
    BookResponse,
    BookListResponse,
    OrderCreate,
    OrderResponse,
    OrderItemResponse,
)
from .order_service import OrderCreationError, OrderCreationService

logger = logging.getLogger(__name__)


def _get_book_or_404(pk: int) -> Book | None:
    """Return Book or None so we can return JSON 404."""
    return Book.objects.filter(pk=pk).first()


class BookListView(APIView):
    """GET list of books."""

    def get(self, request: Request) -> Response:
        qs = Book.objects.all()
        items = [BookResponse.model_validate(obj) for obj in qs]
        payload = BookListResponse(items=items, count=len(items))
        return Response(payload.model_dump(mode="json"), status=status.HTTP_200_OK)


class BookDetailView(APIView):
    """GET a single book."""

    def get(self, request: Request, pk: int) -> Response:
        book = _get_book_or_404(pk)
        if book is None:
            return Response(
                {"error": "Not found", "detail": f"Book with id={pk} not found"},
                status=status.HTTP_404_NOT_FOUND,
            )
        out = BookResponse.model_validate(book)
        return Response(out.model_dump(mode="json"), status=status.HTTP_200_OK)


class PlaceOrderView(APIView):
    """POST to place an order."""

    def post(self, request: Request) -> Response:
        try:
            payload = OrderCreate.model_validate(request.data)
        except Exception as e:
            logger.warning("Order validation failed: %s", e)
            return Response(
                {"error": "Validation failed", "detail": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            order = OrderCreationService().place_order(payload)
        except OrderCreationError as e:
            logger.warning("Order creation failed: %s", e.message)
            body = {"error": e.message, "detail": e.message}
            if e.missing_book_ids:
                body["missing_book_ids"] = e.missing_book_ids
            return Response(body, status=status.HTTP_400_BAD_REQUEST)
        logger.info("Order placed", extra={"order_id": order.id})
        order.refresh_from_db()
        items_qs = order.orderitem_set.select_related("book").all()
        items = [
            OrderItemResponse(
                book_id=oi.book_id,
                quantity=oi.quantity,
                title=oi.book.title,
            )
            for oi in items_qs
        ]
        out = OrderResponse(
            id=order.id,
            status=order.status,
            customer_name=order.customer_name,
            customer_email=order.customer_email,
            shipping_address=order.shipping_address,
            items=items,
            created_at=order.created_at,
            updated_at=order.updated_at,
        )
        return Response(out.model_dump(mode="json"), status=status.HTTP_201_CREATED)
