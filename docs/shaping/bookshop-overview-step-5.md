# Book shop – Step 5: Books and Orders API endpoints

## Summary

Add public API endpoints: list and detail for books (read-only), and place order (POST). Views use Pydantic for request validation; order creation delegates to `OrderCreationService` from step 4 and maps `OrderCreationError` to 400. Response shapes follow step 3 schemas. Same style as items app: DRF APIView, JSON, consistent error format. Assumes **Steps 1–4** are done (models, schemas, order_service).

## Decisions

- **Books:** GET `/api/v1/books/` — list all books, same style as items (no pagination): return `BookListResponse(items=..., count=...)`. GET `/api/v1/books/<id>/` — single book as `BookResponse`; 404 with `{"error": "Not found", "detail": "..."}` if id does not exist.
- **Orders:** POST `/api/v1/orders/` only (no list/detail in this step). Validate body with `OrderCreate.model_validate(request.data)`; on Pydantic error return 400 with `{"error": "Validation failed", "detail": str(e)}`. Call `OrderCreationService().place_order(payload)`; on `OrderCreationError` return 400: include `missing_book_ids` in JSON when present, and `error`/`detail` (or message) for empty items. On success: build `OrderResponse` from the returned `Order` (use `order.orderitem_set.select_related("book")` to build items as `OrderItemResponse(book_id=oi.book_id, quantity=oi.quantity, title=oi.book.title)`), return 201 with `OrderResponse.model_dump(mode="json")`.
- **URLs:** `bookshop/urls.py` with `app_name = "bookshop"`; paths `books/`, `books/<int:pk>/`, `orders/`. Include in `config/urls.py` under `api/v1/` (e.g. `path("api/v1/", include("bookshop.urls"))` or include alongside items so that books and orders live under same prefix; ensure no path clash — e.g. `include("bookshop.urls")` with bookshop urls as `books/`, `books/<int:pk>/`, `orders/` gives `/api/v1/books/`, `/api/v1/books/<pk>/`, `/api/v1/orders/`).
- **Error format:** Match items: `{"error": "...", "detail": "..."}`; for order creation add `"missing_book_ids": [99]` when applicable.
- **Logging:** Log INFO when an order is placed (e.g. order id), consistent with items. Log WARNING or ERROR on exceptions: e.g. WARNING on request validation failure (Pydantic) or on `OrderCreationError` (missing books, empty items); ERROR on unexpected exceptions before returning 500.

## Where to change

- **`bookshop/views.py`** (new file): Helper `_get_book_or_404(pk)` returning `Book | None`. `BookListView` (APIView): get returns `BookListResponse` from `Book.objects.all()`. `BookDetailView` (APIView): get returns `BookResponse` or 404. `PlaceOrderView` (APIView): post validates with `OrderCreate`, calls `OrderCreationService().place_order(payload)`, catches `OrderCreationError` and returns 400 with appropriate body; on success builds `OrderResponse` from order (with prefetched orderitem_set and book), returns 201.
- **`bookshop/urls.py`** (new file): `path("books/", views.BookListView.as_view(), name="book-list")`, `path("books/<int:pk>/", views.BookDetailView.as_view(), name="book-detail")`, `path("orders/", views.PlaceOrderView.as_view(), name="place-order")`; set `app_name = "bookshop"`.
- **`config/urls.py`:** Add `include("bookshop.urls")` so bookshop routes are under `api/v1/` (e.g. second include: `path("api/v1/", include("bookshop.urls"))` — same prefix as items; bookshop urls define `books/` and `orders/` so full paths are `/api/v1/books/`, `/api/v1/orders/`).

## Tests

Add `bookshop/tests/test_api.py`. Use `APIClient`, `reverse` with `bookshop:book-list`, `bookshop:book-detail`, `bookshop:place-order`. `@pytest.mark.django_db` for all.

- **`test_books_list_empty`** — GET books list; assert 200, `items=[], count=0`.
- **`test_books_list_returns_books`** — Create one or two `Book` instances; GET books list; assert 200, count and items with expected ids/titles.
- **`test_book_detail_found`** — Create a `Book`; GET `/api/v1/books/<id>/`; assert 200 and response has id, title, author, price, description.
- **`test_book_detail_not_found`** — GET `/api/v1/books/99999/`; assert 404 and JSON has `error` (e.g. "Not found").
- **`test_place_order_success`** — Create a `Book`. POST `/api/v1/orders/` with valid JSON (customer_name, customer_email, shipping_address, items=[{book_id, quantity}]); assert 201; assert response has id, status "PENDING", items with book_id, quantity, title; assert `Order` and `OrderItem` exist in DB.
- **`test_place_order_validation_error`** — POST with invalid payload (e.g. missing customer_email or invalid type); assert 400 and body contains "Validation failed" or "error".
- **`test_place_order_missing_book_id_returns_400`** — POST with valid shape but `book_id` that does not exist; assert 400 and response JSON includes `missing_book_ids` (and optionally error message).
- **`test_place_order_empty_items_returns_400`** — POST with `items=[]`; assert 400.

Run with: `uv run pytest bookshop/tests/test_api.py -v`.
