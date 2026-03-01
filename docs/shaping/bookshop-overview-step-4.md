# Book shop – Step 4: Order creation service (business logic)

## Summary

Add a dedicated, well-tested class that creates an order from Pydantic-validated input (`OrderCreate` from step 3). The service validates that all referenced book ids exist, rejects empty line items, and creates `Order` and `OrderItem` records in one atomic transaction. Callers (e.g. the view in step 5) catch a custom exception to return 400. Assumes **Steps 1–3** are done (models, schemas).

## Decisions

- **Module and class:** `bookshop/order_service.py` with class `OrderCreationService`. Single public method: `place_order(self, payload: OrderCreate) -> Order` — validates, then creates Order + OrderItems; returns the created `Order` instance. (Business logic lives in its own file per project convention.)
- **Validation:** (1) Reject empty `payload.items` — raise a clear error. (2) Resolve all `book_id`s from payload to existing `Book` rows; if any id is missing, raise with the list of missing ids so the view can return 400 with e.g. `{"error": "Unknown book ids", "missing_book_ids": [99]}`.
- **Custom exception:** Define in the same module (e.g. `class OrderCreationError(Exception)`). Hold `missing_book_ids: list[int]` when books are missing; for empty items use the same exception with an empty or distinct attribute/message (e.g. `message: str` or a separate `EmptyItemsError`). View in step 5 will catch and map to 400. Use one exception with optional `missing_book_ids` and a message; if `missing_book_ids` is non-empty, view returns that in JSON; if empty items, message like "At least one line item is required".
- **Atomicity:** Create the `Order` and all `OrderItem` rows inside a single DB transaction (`transaction.atomic()`); on validation failure do not create any order; on any error after starting the transaction, roll back.
- **Input:** Accept `OrderCreate` (from `bookshop.schemas`); use `payload.customer_name`, `payload.customer_email`, `payload.shipping_address`, `payload.items` (list of `OrderItemCreate` with `book_id`, `quantity`).

## Where to change

- **`bookshop/order_service.py`** (new file): Define `OrderCreationError(Exception)` with attributes for missing book ids and/or message. Define `OrderCreationService` with `place_order(payload: OrderCreate) -> Order`: validate items non-empty; validate all book ids exist (query `Book.objects.filter(id__in=...).values_list("id", flat=True)`), collect missing ids and raise if any; inside `transaction.atomic()`: create `Order`, then create `OrderItem` for each payload item; return the order.
- No changes to models, schemas, or views in this step.

## Tests

Add `bookshop/tests/test_order_service.py`. Use `@pytest.mark.django_db` and the real DB. Use `OrderCreate` and `OrderItemCreate` from `bookshop.schemas`.

- **`test_place_order_creates_order_and_items`** — Create two `Book` instances. Build `OrderCreate` with customer fields and `items=[OrderItemCreate(book_id=book1.id, quantity=2), OrderItemCreate(book_id=book2.id, quantity=1)]`. Call `OrderCreationService().place_order(payload)`. Assert returned object is an `Order` with correct customer_name, customer_email, shipping_address, status "PENDING". Assert `order.orderitem_set.count() == 2`; assert the two OrderItems have correct book and quantity.
- **`test_place_order_missing_book_id_raises`** — Create one `Book` (id=1). Build `OrderCreate` with items including `book_id=1` and `book_id=999` (nonexistent). Call `place_order`; expect `OrderCreationError` with `missing_book_ids` containing 999. Assert no `Order` was created (e.g. `Order.objects.count() == 0` or count before/after unchanged).
- **`test_place_order_empty_items_raises`** — Build `OrderCreate` with `items=[]`. Call `place_order`; expect `OrderCreationError` (or equivalent) so view can return 400. Assert no Order created.
- **`test_place_order_all_missing_book_ids`** — Build `OrderCreate` with items with only nonexistent book ids. Expect `OrderCreationError` with all those ids in `missing_book_ids`; no Order created.
- **`test_place_order_transaction_rollback`** (optional but good): Simulate a failure after creating Order (e.g. invalid data in one of the OrderItems if possible, or mock) and assert no Order is persisted; or rely on missing_book_id test as proof that on validation failure no order is created.

Run with: `uv run pytest bookshop/tests/test_order_service.py -v`.
