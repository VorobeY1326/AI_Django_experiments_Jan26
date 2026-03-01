"""Pydantic schemas for bookshop API request/response."""
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class BookResponse(BaseModel):
    """JSON response for a single book."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    author: str
    price: Decimal
    description: str
    created_at: datetime
    updated_at: datetime


class BookListResponse(BaseModel):
    """JSON response for list of books."""

    items: list[BookResponse]
    count: int


class OrderItemCreate(BaseModel):
    """Single line item for creating an order."""

    book_id: int
    quantity: int = Field(ge=1)


class OrderCreate(BaseModel):
    """Input for placing an order."""

    customer_name: str
    customer_email: str
    shipping_address: str
    items: list[OrderItemCreate]


class OrderItemResponse(BaseModel):
    """Line item in order response (book snapshot)."""

    book_id: int
    quantity: int
    title: str


class OrderResponse(BaseModel):
    """JSON response for an order."""

    id: int
    status: str
    customer_name: str
    customer_email: str
    shipping_address: str
    items: list[OrderItemResponse]
    created_at: datetime
    updated_at: datetime
