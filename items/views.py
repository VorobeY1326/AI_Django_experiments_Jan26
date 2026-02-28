"""API views for items. Uses DRF APIView + Pydantic (no DRF serializers)."""
import logging

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response

from .models import Item
from .schemas import ItemCreate, ItemUpdate, ItemResponse, ItemListResponse

logger = logging.getLogger(__name__)


def _get_item_or_404(pk: int) -> Item | None:
    """Return Item or None so we can return JSON 404."""
    return Item.objects.filter(pk=pk).first()


class ItemListCreateView(APIView):
    """GET list of items, POST to create."""

    def get(self, request: Request) -> Response:
        qs = Item.objects.all()
        items = [ItemResponse.model_validate(obj) for obj in qs]
        payload = ItemListResponse(items=items, count=len(items))
        return Response(payload.model_dump(mode="json"), status=status.HTTP_200_OK)

    def post(self, request: Request) -> Response:
        try:
            body = ItemCreate.model_validate(request.data)
        except Exception as e:
            return Response(
                {"error": "Validation failed", "detail": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )
        item = Item.objects.create(
            name=body.name,
            description=body.description,
            is_active=body.is_active,
        )
        logger.info("Item created", extra={"item_id": item.id, "name": item.name})
        out = ItemResponse.model_validate(item)
        return Response(out.model_dump(mode="json"), status=status.HTTP_201_CREATED)


class ItemDetailView(APIView):
    """GET, PUT, PATCH, DELETE a single item."""

    def get(self, request: Request, pk: int) -> Response:
        item = _get_item_or_404(pk)
        if item is None:
            return Response(
                {"error": "Not found", "detail": f"Item with id={pk} not found"},
                status=status.HTTP_404_NOT_FOUND,
            )
        out = ItemResponse.model_validate(item)
        return Response(out.model_dump(mode="json"), status=status.HTTP_200_OK)

    def put(self, request: Request, pk: int) -> Response:
        item = _get_item_or_404(pk)
        if item is None:
            return Response(
                {"error": "Not found", "detail": f"Item with id={pk} not found"},
                status=status.HTTP_404_NOT_FOUND,
            )
        try:
            body = ItemCreate.model_validate(request.data)
        except Exception as e:
            return Response(
                {"error": "Validation failed", "detail": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )
        item.name = body.name
        item.description = body.description
        item.is_active = body.is_active
        item.save()
        out = ItemResponse.model_validate(item)
        return Response(out.model_dump(mode="json"), status=status.HTTP_200_OK)

    def patch(self, request: Request, pk: int) -> Response:
        item = _get_item_or_404(pk)
        if item is None:
            return Response(
                {"error": "Not found", "detail": f"Item with id={pk} not found"},
                status=status.HTTP_404_NOT_FOUND,
            )
        try:
            body = ItemUpdate.model_validate(request.data)
        except Exception as e:
            return Response(
                {"error": "Validation failed", "detail": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )
        if body.name is not None:
            item.name = body.name
        if body.description is not None:
            item.description = body.description
        if body.is_active is not None:
            item.is_active = body.is_active
        item.save()
        out = ItemResponse.model_validate(item)
        return Response(out.model_dump(mode="json"), status=status.HTTP_200_OK)

    def delete(self, request: Request, pk: int) -> Response:
        item = _get_item_or_404(pk)
        if item is None:
            return Response(
                {"error": "Not found", "detail": f"Item with id={pk} not found"},
                status=status.HTTP_404_NOT_FOUND,
            )
        item.delete()
        logger.info("Item deleted", extra={"item_id": pk})
        return Response(status=status.HTTP_204_NO_CONTENT)
