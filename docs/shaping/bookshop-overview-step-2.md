# Book shop – Step 2: Order and OrderItem models

## Summary

Add `Order` and `OrderItem` models to the `bookshop` app. Order holds status, customer name/email, shipping address, and timestamps. OrderItem links an order to a book with a quantity. Create and apply a new migration. Assumes **Step 1** is done (Book model exists).

## Decisions

- **Order.status:** `CharField(max_length=20)` with choices: `PENDING`, `CONFIRMED`, `SHIPPED`, `DELIVERED`; default `PENDING`. Use a constant list (e.g. `Order.STATUS_CHOICES`) and `status = models.CharField(..., choices=..., default="PENDING")`.
- **Order fields:** `customer_name` and `customer_email` — `CharField(max_length=255)`; `shipping_address` — `TextField`. `created_at`, `updated_at` (auto_now_add / auto_now).
- **OrderItem:** `order` — FK to `Order`, `on_delete=CASCADE`; `book` — FK to `Book`, `on_delete=PROTECT`; `quantity` — `PositiveIntegerField`.
- **Ordering / __str__:** Order: `Meta.ordering = ["-created_at"]`; `__str__` e.g. `"Order #{}".format(self.id)` or include customer_email for admin. OrderItem: `__str__` e.g. `"{} x {}".format(self.book, self.quantity)`.

## Where to change

- **`bookshop/models.py`:** Add `Order` (status, customer_name, customer_email, shipping_address, created_at, updated_at; Meta.ordering; __str__). Add `OrderItem` (order, book, quantity; __str__). Keep existing `Book` model from step 1.
- **Migrations:** Create new migration for Order and OrderItem (e.g. `bookshop/migrations/0002_order_orderitem.py`); run `migrate`.

## Tests

Add or extend `bookshop/tests/test_models.py`:

- **`test_order_create`** — Create an `Order` with status, customer_name, customer_email, shipping_address; assert id, all fields, created_at/updated_at set.
- **`test_order_default_status`** — Create an `Order` without setting status; assert `order.status == "PENDING"`.
- **`test_order_str`** — Create an `Order`; assert `str(order)` contains the order id (e.g. `"Order #1"` or similar).
- **`test_order_item_create`** — Create a `Book` and an `Order`; create an `OrderItem` with order, book, quantity=2; assert order_item.order_id, order_item.book_id, order_item.quantity == 2.
- **`test_order_item_str`** — Create OrderItem linking a book (with title "X") and quantity 3; assert `str(order_item)` includes "X" and "3" (or equivalent).

Run with: `uv run pytest bookshop/tests/test_models.py -v`.
