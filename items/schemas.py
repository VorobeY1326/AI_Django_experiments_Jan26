"""Pydantic schemas for API request/response."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ItemCreate(BaseModel):
    """Input for creating an item."""

    name: str
    description: str = ""
    is_active: bool = True


class ItemUpdate(BaseModel):
    """Input for updating an item (partial)."""

    name: str | None = None
    description: str | None = None
    is_active: bool | None = None


class ItemResponse(BaseModel):
    """JSON response for a single item."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str
    is_active: bool
    created_at: datetime
    updated_at: datetime


class ItemListResponse(BaseModel):
    """JSON response for list of items."""

    items: list[ItemResponse]
    count: int
