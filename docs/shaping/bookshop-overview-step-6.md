# Book shop – Step 6: Admin for books and orders

## Summary

Register `Book` and `Order` (with `OrderItem` inline) in Django Admin so staff can manage the catalog and view/update orders. Book: list, search, filter. Order: list with status/customer/date, filter by status, inline line items, editable status and customer/shipping fields. Assumes **Steps 1–2** are done (Book, Order, OrderItem models exist). No API or view changes.

## Decisions

- **BookAdmin:** `list_display = ("title", "author", "price", "created_at")`. `search_fields = ("title", "author", "description")`. `list_filter`: optional (e.g. no filter if not needed) or by a useful field; overview says "if useful" — can add `list_filter = ("author",)` or leave empty. Ordering: use model’s default (`-created_at`) or set `ordering = ("-created_at",)`.
- **OrderAdmin:** `list_display = ("id", "status", "customer_email", "created_at")`. `list_filter = ("status",)`. Use an inline for `OrderItem`: `OrderItemInline` (TabularInline or StackedInline) with `model = OrderItem`, `extra = 0` (or 1 for quick add). Inline shows `book` and `quantity`; `order` is the parent so omit from inline fields or make read-only. Order form: include `status`, `customer_name`, `customer_email`, `shipping_address` in `fields` or `fieldsets` so admins can edit them; inline shows line items.
- **OrderItem:** Register only as inline on Order (no standalone OrderItem admin in list), unless we want a separate admin for OrderItem — overview says "Use OrderItem inline so admins see line items", so inline only is enough.
- **Naming:** `BookAdmin`, `OrderAdmin`, `OrderItemInline` in `bookshop/admin.py`.

## Where to change

- **`bookshop/admin.py`:** Import `Book`, `Order`, `OrderItem` from `.models`. Register `Book` with `BookAdmin` (list_display, search_fields, list_filter as above). Define `OrderItemInline(admin.TabularInline)` with model `OrderItem`, fields `("book", "quantity")`, `extra = 0`. Register `Order` with `OrderAdmin`: list_display, list_filter, inlines = [OrderItemInline], and fieldsets or fields so status and customer/shipping are editable.

## Tests

No tests for the default Django admin functionality