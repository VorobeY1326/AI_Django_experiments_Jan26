# Book shop – Step 3: Pydantic schemas for books and orders

## Summary

Add Pydantic request/response schemas for the books API and for placing an order. Book: response and list wrapper. Order: create schema (input for POST) with line items and customer/shipping fields; response schema with order fields and line items (including book snapshot for display). No views or services in this step; schemas only. Assumes **Step 1** and **Step 2** are done (Book, Order, OrderItem models exist).

## Decisions

- **Book schemas:** `BookResponse` — id, title, author, price (Decimal), description, created_at, updated_at; `model_config = ConfigDict(from_attributes=True)` so it can be built from a `Book` instance. `BookListResponse` — items: list[BookResponse], count: int (same pattern as items app).
- **Order create (input):** `OrderItemCreate` — book_id: int, quantity: int with `Field(ge=1)` (at least one). `OrderCreate` — customer_name: str, customer_email: str, shipping_address: str, items: list[OrderItemCreate]. No default for items; empty list allowed at schema level (step 4 service can reject empty).
- **Order response:** `OrderItemResponse` — book_id: int, quantity: int, title: str (book snapshot so client can show line without extra fetch). `OrderResponse` — id, status, customer_name, customer_email, shipping_address, items: list[OrderItemResponse], created_at, updated_at. Built explicitly in the view from `Order` + related `OrderItem`/`Book` (no from_attributes for OrderResponse).
- **Naming:** Match overview: `OrderCreate`, `OrderResponse`, `OrderItemCreate`, `OrderItemResponse`; book: `BookResponse`, `BookListResponse`.

## Where to change

- **`bookshop/schemas.py`** (new file): Define all schemas above. Use `from datetime import datetime` and `from decimal import Decimal`; use `pydantic.BaseModel`, `ConfigDict`, `Field` where needed.

## Tests

Add `bookshop/tests/test_schemas.py` (or equivalent under `bookshop/tests/`):

- **`test_book_response_from_attributes`** — Build a `Book` instance (with id, title, author, price, description, created_at, updated_at); call `BookResponse.model_validate(book)`; assert all fields match. Requires DB (pytest-django); use `@pytest.mark.django_db` and create a real Book.
- **`test_book_list_response`** — Build `BookListResponse(items=[...], count=1)` with one `BookResponse`; assert `model_dump(mode="json")` has "items" and "count" and item has expected keys.
- **`test_order_create_valid`** — Build `OrderCreate(customer_name="Jane", customer_email="j@e.com", shipping_address="Addr", items=[OrderItemCreate(book_id=1, quantity=2)])`; assert model parses and `.items[0].quantity == 2`.
- **`test_order_create_rejects_negative_quantity`** — Build `OrderCreate(..., items=[OrderItemCreate(book_id=1, quantity=0)])`; expect Pydantic `ValidationError`. Similarly quantity=-1 if applicable.
- **`test_order_response_structure`** — Build `OrderResponse(id=1, status="PENDING", customer_name="J", customer_email="j@e.com", shipping_address="A", items=[OrderItemResponse(book_id=1, quantity=1, title="Book")], created_at=..., updated_at=...)`; assert `model_dump(mode="json")` contains expected keys and types (e.g. items is list, each has book_id, quantity, title).

Run with: `uv run pytest bookshop/tests/test_schemas.py -v`.
